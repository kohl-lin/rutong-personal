#!/usr/bin/env python3
"""Offline monthly checks. See references/monthly-workflow.md for JSON schema."""
import argparse
import json
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from zoneinfo import ZoneInfo

THRESHOLD = Decimal('200000')
FACTORS = {'hours/month': Decimal('255'), 'usd/month': Decimal('12'),
           'usd/year': Decimal('1')}
STAGES = {'before_parallel', 'parallel_run', 'live', 'cancelled', 'suspended', 'unknown'}


def annualize(value, unit):
    if value is None or value == '':
        return None
    if unit not in FACTORS:
        raise ValueError(f'Unsupported unit: {unit!r}')
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f'Invalid amount: {value!r}') from exc
    if not number.is_finite() or number < 0:
        raise ValueError(f'Amount requires review: {value!r}')
    return number * FACTORS[unit]


def audit_required(direct, indirect):
    if direct is not None and direct > THRESHOLD:
        return True
    # Amounts are nonnegative; a known component above threshold guarantees TTL > threshold.
    if indirect is not None and indirect > THRESHOLD:
        return True
    if direct is None or indirect is None:
        return None
    return direct + indirect > THRESHOLD


def text_lengths(value):
    return {'characters': len(value), 'utf16_units': len(value.encode('utf-16-le')) // 2,
            'fits_512': len(value) <= 512 and len(value.encode('utf-16-le')) // 2 <= 512}


def check_project(project, today):
    issues = []
    values = {}
    for field in ('direct', 'indirect'):
        try:
            values[field] = annualize(project.get(field), project.get(field + '_unit'))
        except ValueError as exc:
            values[field] = None
            issues.append(f'{field}: {exc}')
    direct, indirect = values['direct'], values['indirect']
    total = direct + indirect if direct is not None and indirect is not None else None
    stage = project.get('stage', 'unknown')
    if stage not in STAGES or stage == 'unknown':
        issues.append('unknown_stage')
    if stage == 'live':
        if direct is None:
            issues.append('impact_incomplete')
        if direct == 0 and indirect in (None, 0):
            issues.append('zero_impact_needs_explanation')
    deadline = project.get('completion_date')
    if deadline:
        try:
            overdue_date = date.fromisoformat(deadline) < today
            if overdue_date and stage == 'before_parallel':
                issues.append('overdue_before_parallel')
            elif overdue_date and stage in ('cancelled', 'suspended'):
                issues.append('past_due_inactive_review')
            elif overdue_date and (stage not in STAGES or stage == 'unknown'):
                issues.append('past_due_stage_unknown')
        except (ValueError, TypeError):
            issues.append('invalid_completion_date')
    else:
        issues.append('completion_date_missing')
    return {'id': project['id'], 'direct': direct, 'indirect': indirect, 'ttl': total,
            'audit_required': audit_required(direct, indirect), 'issues': issues}


def index_rows(rows):
    result = {}
    for row in rows:
        identity = row.get('id')
        if not isinstance(identity, str) or not identity.strip():
            raise ValueError('Each project requires a verified, nonempty string ID')
        if identity in result:
            raise ValueError(f'Duplicate project ID: {identity}')
        result[identity] = row
    return result


def compare(payload, today):
    current, previous = index_rows(payload.get('current', [])), index_rows(payload.get('previous', []))
    now = {key: check_project(row, today) for key, row in current.items()}
    old = {key: check_project(row, today) for key, row in previous.items()}
    changes = []
    for key in sorted(current.keys() & previous.keys()):
        for field in ('direct', 'indirect', 'ttl'):
            before, after = old[key][field], now[key][field]
            if before == after:
                continue
            delta = after - before if before is not None and after is not None else None
            percent = delta / before * 100 if delta is not None and before != 0 else None
            changes.append({'id': key, 'field': field, 'previous': before, 'current': after,
                            'delta': delta, 'percent': percent,
                            'baseline': 'missing' if before is None else 'zero' if before == 0 else 'known'})
        for field in ('stage', 'completion_date'):
            if previous[key].get(field) != current[key].get(field):
                changes.append({'id': key, 'field': field, 'previous': previous[key].get(field),
                                'current': current[key].get(field)})
        if old[key]['audit_required'] != now[key]['audit_required']:
            changes.append({'id': key, 'field': 'audit_required', 'previous': old[key]['audit_required'],
                            'current': now[key]['audit_required']})
    new_ids = current.keys() - previous.keys()
    excluded = sorted(key for key in new_ids if current[key].get('stage') in ('cancelled', 'suspended'))
    return {'checked_on': today.isoformat(), 'timezone': 'Asia/Shanghai',
            'added': sorted(new_ids - set(excluded)), 'excluded_new_inactive': excluded,
            'missing_from_source': sorted(previous.keys() - current.keys()),
            'projects': list(now.values()), 'changes': changes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='JSON with current/previous arrays; amounts and units documented in monthly-workflow.md')
    parser.add_argument('--today', help='ISO check date, defaults to current date in Asia/Shanghai')
    args = parser.parse_args()
    today = date.fromisoformat(args.today) if args.today else datetime.now(ZoneInfo('Asia/Shanghai')).date()
    with open(args.input, encoding='utf-8') as stream:
        payload = json.load(stream, parse_float=Decimal)
    print(json.dumps(compare(payload, today), ensure_ascii=False, indent=2,
                     default=lambda value: str(value) if isinstance(value, Decimal) else value))


if __name__ == '__main__':
    main()
