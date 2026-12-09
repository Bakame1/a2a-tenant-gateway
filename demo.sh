#!/usr/bin/env bash
set -euo pipefail

ORCH_URL="${ORCH_URL:-http://localhost:8000}"
DOCS_URL="${DOCS_URL:-http://localhost:8001}"
CALC_URL="${CALC_URL:-http://localhost:8002}"

ACME_KEY="key-acme-xxx"
BETA_KEY="key-beta-yyy"

BLUE='\033[1;34m'
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

pretty_json() {
    if command -v jq >/dev/null 2>&1; then
        jq .
    else
        uv run python -m json.tool
    fi
}

json_field() {
    local payload="$1"
    local expr="$2"
    uv run python -c "import json, sys; data = json.loads(sys.argv[1]); print(${expr})" "$payload"
}

rm -rf runtime/tenant_a runtime/tenant_b

echo -e "${BLUE}=== A2A Agent Discovery Cards ===${NC}"
curl -s "${DOCS_URL}/.well-known/agent.json" | pretty_json
curl -s "${CALC_URL}/.well-known/agent.json" | pretty_json

ALL_PASS=1
declare -a ROWS

# Scenario 1: tenant_a / short math
echo -e "${BLUE}=== Scenario 1: tenant_a / short math (s1-acme) ===${NC}"
RESP1=$(curl -s -w "\n%{http_code}" -X POST "${ORCH_URL}/ask" \
    -H "Content-Type: application/json" \
    -H "X-API-Key: ${ACME_KEY}" \
    -d '{"user_id":"alice","session_id":"s1-acme","question":"How much is 12 * 7?"}')
CODE1=$(printf '%s\n' "$RESP1" | tail -n1)
BODY1=$(printf '%s\n' "$RESP1" | sed '$d')
printf '%s\n' "$BODY1" | pretty_json
AGENT1=$(json_field "$BODY1" 'data.get("trace", {}).get("agent", "")')
TIER1=$(json_field "$BODY1" 'data.get("trace", {}).get("model_tier", "")')
REASON1=$(json_field "$BODY1" 'data.get("trace", {}).get("routing_reason", "")')
if [[ "$CODE1" == "200" && "$AGENT1" == "calculator" && "$TIER1" == "small" && "$REASON1" == *"math_pattern | short_question"* ]]; then
    PASS1="✅"
else
    PASS1="❌"; ALL_PASS=0
fi
ROWS+=("1        | 200/calc/small        | ${CODE1}/${AGENT1}/${TIER1} | ${PASS1}")

# Scenario 2: tenant_a / long docs question (>200 chars)
echo -e "${BLUE}=== Scenario 2: tenant_a / long docs question (s1-acme) ===${NC}"
LONG_Q="Please explain the refund policy and support escalation procedure in complete detail, including starter quota limits, enterprise SLA schedules, P1 incident acknowledgement timelines, and tenant data retention rules for our quarterly compliance review."
RESP2=$(curl -s -w "\n%{http_code}" -X POST "${ORCH_URL}/ask" \
    -H "Content-Type: application/json" \
    -H "X-API-Key: ${ACME_KEY}" \
    -d "{\"user_id\":\"alice\",\"session_id\":\"s1-acme\",\"question\":\"${LONG_Q}\"}")
CODE2=$(printf '%s\n' "$RESP2" | tail -n1)
BODY2=$(printf '%s\n' "$RESP2" | sed '$d')
printf '%s\n' "$BODY2" | pretty_json
AGENT2=$(json_field "$BODY2" 'data.get("trace", {}).get("agent", "")')
TIER2=$(json_field "$BODY2" 'data.get("trace", {}).get("model_tier", "")')
REASON2=$(json_field "$BODY2" 'data.get("trace", {}).get("routing_reason", "")')
if [[ "$CODE2" == "200" && "$AGENT2" == "docs" && "$TIER2" == "large" && "$REASON2" == *"docs_pattern | long_question"* ]]; then
    PASS2="✅"
else
    PASS2="❌"; ALL_PASS=0
fi
ROWS+=("2        | 200/docs/large        | ${CODE2}/${AGENT2}/${TIER2} | ${PASS2}")

# Scenario 3: tenant_b / long docs question (>200 chars, capped to small)
echo -e "${BLUE}=== Scenario 3: tenant_b / long docs question (s1-beta, policy cap) ===${NC}"
RESP3=$(curl -s -w "\n%{http_code}" -X POST "${ORCH_URL}/ask" \
    -H "Content-Type: application/json" \
    -H "X-API-Key: ${BETA_KEY}" \
    -d "{\"user_id\":\"bob\",\"session_id\":\"s1-beta\",\"question\":\"${LONG_Q}\"}")
CODE3=$(printf '%s\n' "$RESP3" | tail -n1)
BODY3=$(printf '%s\n' "$RESP3" | sed '$d')
printf '%s\n' "$BODY3" | pretty_json
AGENT3=$(json_field "$BODY3" 'data.get("trace", {}).get("agent", "")')
TIER3=$(json_field "$BODY3" 'data.get("trace", {}).get("model_tier", "")')
REASON3=$(json_field "$BODY3" 'data.get("trace", {}).get("routing_reason", "")')
if [[ "$CODE3" == "200" && "$AGENT3" == "docs" && "$TIER3" == "small" && "$REASON3" == *"capped_by_tenant_policy"* ]]; then
    PASS3="✅"
else
    PASS3="❌"; ALL_PASS=0
fi
ROWS+=("3        | 200/docs/small/capped | ${CODE3}/${AGENT3}/${TIER3} | ${PASS3}")

# Scenario 4: tenant_b / math question -> 403
echo -e "${BLUE}=== Scenario 4: tenant_b / math question (403 authorization) ===${NC}"
RESP4=$(curl -s -w "\n%{http_code}" -X POST "${ORCH_URL}/ask" \
    -H "Content-Type: application/json" \
    -H "X-API-Key: ${BETA_KEY}" \
    -d '{"user_id":"bob","session_id":"s1-beta","question":"How much is 12 * 7?"}')
CODE4=$(printf '%s\n' "$RESP4" | tail -n1)
BODY4=$(printf '%s\n' "$RESP4" | sed '$d')
printf '%s\n' "$BODY4" | pretty_json
DETAIL4=$(json_field "$BODY4" 'data.get("detail", "")')
if [[ "$CODE4" == "403" && "$DETAIL4" == "agent 'calculator' not allowed for tenant 'tenant_b'" ]]; then
    PASS4="✅"
else
    PASS4="❌"; ALL_PASS=0
fi
ROWS+=("4        | 403                   | ${CODE4}                   | ${PASS4}")

# Scenario 5: unknown API key -> 401
echo -e "${BLUE}=== Scenario 5: unknown API key (401 authentication) ===${NC}"
RESP5=$(curl -s -w "\n%{http_code}" -X POST "${ORCH_URL}/ask" \
    -H "Content-Type: application/json" \
    -H "X-API-Key: invalid-key" \
    -d '{"user_id":"mallory","session_id":"s1-acme","question":"Explain the refund policy"}')
CODE5=$(printf '%s\n' "$RESP5" | tail -n1)
BODY5=$(printf '%s\n' "$RESP5" | sed '$d')
printf '%s\n' "$BODY5" | pretty_json
if [[ "$CODE5" == "401" ]]; then
    PASS5="✅"
else
    PASS5="❌"; ALL_PASS=0
fi
ROWS+=("5        | 401                   | ${CODE5}                   | ${PASS5}")

# Scenario 6: tenant_b reads tenant_a's session s1-acme -> 404
echo -e "${BLUE}=== Scenario 6: tenant_b reads tenant_a session s1-acme (404 anti-leak) ===${NC}"
RESP6=$(curl -s -w "\n%{http_code}" -X GET "${ORCH_URL}/sessions/s1-acme" \
    -H "X-API-Key: ${BETA_KEY}")
CODE6=$(printf '%s\n' "$RESP6" | tail -n1)
BODY6=$(printf '%s\n' "$RESP6" | sed '$d')
printf '%s\n' "$BODY6" | pretty_json
if [[ "$CODE6" == "404" ]]; then
    PASS6="✅"
else
    PASS6="❌"; ALL_PASS=0
fi
ROWS+=("6        | 404                   | ${CODE6}                   | ${PASS6}")

# Scenario 7: physical isolation on filesystem
echo -e "${BLUE}=== Scenario 7: physical filesystem isolation ===${NC}"
ls -R runtime/
echo "--- runtime/tenant_a/sessions/s1-acme.jsonl ---"
cat runtime/tenant_a/sessions/s1-acme.jsonl
echo "--- runtime/tenant_b/sessions/s1-beta.jsonl ---"
cat runtime/tenant_b/sessions/s1-beta.jsonl

if [[ -f runtime/tenant_a/sessions/s1-acme.jsonl && -f runtime/tenant_b/sessions/s1-beta.jsonl ]] \
    && grep -q '"tenant_id": "tenant_a"' runtime/tenant_a/sessions/s1-acme.jsonl \
    && ! grep -q '"tenant_id": "tenant_b"' runtime/tenant_a/sessions/s1-acme.jsonl \
    && grep -q '"tenant_id": "tenant_b"' runtime/tenant_b/sessions/s1-beta.jsonl \
    && ! grep -q '"tenant_id": "tenant_a"' runtime/tenant_b/sessions/s1-beta.jsonl; then
    PASS7="✅"
else
    PASS7="❌"; ALL_PASS=0
fi
ROWS+=("7        | disjoint files        | disjoint              | ${PASS7}")

echo ""
echo "Scenario | Expected              | Got                   | Pass"
echo "---------+-----------------------+-----------------------+-----"
for row in "${ROWS[@]}"; do
    echo "$row"
done

if [[ "$ALL_PASS" -eq 1 ]]; then
    echo -e "${GREEN}All 7 scenarios passed.${NC}"
    exit 0
else
    echo -e "${RED}One or more scenarios failed.${NC}"
    exit 1
fi
