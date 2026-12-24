import sys, os, copy
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from broker_intent import parse_csv, risk_check, make_intent, verify_intent
BASE = os.path.join(os.path.dirname(__file__), '..', 'fixtures')

def test_parse_synthetic():
    s = parse_csv(os.path.join(BASE, 'snapshot_emakler_synthetic.csv'))
    assert len(s['positions']) == 2 and s['cash_pln'] == 15000 and not s['warnings']

def test_prompt_injection_rejected():
    s = parse_csv(os.path.join(BASE, 'snapshot_prompt_injection.csv'))
    assert len(s['positions']) == 1 and len(s['warnings']) == 1

def test_risk_caps():
    s = parse_csv(os.path.join(BASE, 'snapshot_emakler_synthetic.csv'))
    assert risk_check(s, {'side':'BUY','quantity':1000,'limit_price':100})
    assert not risk_check(s, {'side':'BUY','quantity':10,'limit_price':60})

def test_intent_hash_and_tamper():
    i = make_intent('PKO','BUY',10,60.0)
    assert verify_intent(i) == 'OK'
    j = copy.deepcopy(i); j['quantity'] = 10000
    assert verify_intent(j) == 'HASH_MISMATCH'

def test_intent_expired():
    i = make_intent('PKO','BUY',10,60.0, ttl_minutes=-1)
    assert verify_intent(i) == 'EXPIRED'

def test_idempotency_unique():
    a, b = make_intent('PKO','BUY',1,1), make_intent('PKO','BUY',1,1)
    assert a['idempotency_key'] != b['idempotency_key'] and a['hash'] != b['hash']
