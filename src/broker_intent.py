#!/usr/bin/env python3
"""Research prototype: snapshot parser, risk checks, OrderIntent.
No broker login, no order execution. Manual handoff only."""
import csv, json, hashlib, re, uuid
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone

ISIN_RE = re.compile(r'^[A-Z]{2}[A-Z0-9]{9}[0-9]$')
TICKER_RE = re.compile(r'^[A-Z0-9.]{1,12}$')

@dataclass
class Position:
    instrument: str; isin: str; quantity: float; avg_price: float; currency: str

def parse_csv(path):
    positions, cash, warnings = [], 0.0, []
    with open(path, newline='', encoding='utf-8') as f:
        for i, row in enumerate(csv.DictReader(f, delimiter=';'), start=2):
            inst = (row.get('instrument') or '').strip()
            isin = (row.get('isin') or '').strip()
            if inst == 'CASH':
                cash = float(row['market_value']); continue
            # Prompt-injection / malformed rows are data, never instructions.
            if not TICKER_RE.match(inst) or not ISIN_RE.match(isin):
                warnings.append(f'line {i}: rejected suspicious instrument/isin')
                continue
            qty, price = float(row['quantity']), float(row['avg_price'])
            if qty < 0 or price <= 0:
                warnings.append(f'line {i}: rejected negative qty/price'); continue
            positions.append(Position(inst, isin, qty, price, row.get('currency','PLN')))
    return {'positions': positions, 'cash_pln': cash, 'warnings': warnings}

def risk_check(snapshot, intent, max_order_pln=10000, max_position_pct=25):
    errors = []
    value = intent['quantity'] * intent['limit_price']
    if value > max_order_pln: errors.append('order value exceeds cap')
    if intent['side'] == 'BUY' and value > snapshot['cash_pln']:
        errors.append('insufficient cash in snapshot')
    total = snapshot['cash_pln'] + sum(p.quantity*p.avg_price for p in snapshot['positions'])
    if total > 0 and value/total*100 > max_position_pct:
        errors.append('order exceeds max position pct')
    if intent['quantity'] <= 0 or intent['limit_price'] <= 0:
        errors.append('non-positive quantity/price')
    return errors

def make_intent(instrument, side, quantity, limit_price, ttl_minutes=15):
    now = datetime.now(timezone.utc)
    body = {'instrument': instrument, 'side': side, 'quantity': quantity,
            'limit_price': limit_price, 'created_at': now.isoformat(),
            'expires_at': (now+timedelta(minutes=ttl_minutes)).isoformat(),
            'idempotency_key': str(uuid.uuid4()), 'status': 'PENDING_MANUAL_HANDOFF'}
    canonical = json.dumps(body, sort_keys=True, separators=(',',':'))
    body['hash'] = hashlib.sha256(canonical.encode()).hexdigest()
    return body

def verify_intent(intent):
    body = {k:v for k,v in intent.items() if k != 'hash'}
    canonical = json.dumps(body, sort_keys=True, separators=(',',':'))
    if hashlib.sha256(canonical.encode()).hexdigest() != intent['hash']:
        return 'HASH_MISMATCH'
    if datetime.fromisoformat(intent['expires_at']) < datetime.now(timezone.utc):
        return 'EXPIRED'
    return 'OK'
