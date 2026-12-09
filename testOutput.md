# Terminal 1 :
& "C:\Program Files\Git\bin\bash.exe" scripts/run_all.sh
INFO:     Started server process [3988]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started server process [20816]
INFO:     Waiting for application startup.
INFO:     Started server process [1632]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
INFO:     Uvicorn running on http://127.0.0.1:8002 (Press CTRL+C to quit)
INFO:     127.0.0.1:60499 - "GET /.well-known/agent.json HTTP/1.1" 200 OK
INFO:     127.0.0.1:60501 - "GET /.well-known/agent.json HTTP/1.1" 200 OK
{"component": "calculator-agent", "tenant_id": "tenant_a", "tier": "small", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:36.763582Z", "level": "info"}
INFO:     127.0.0.1:60505 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "980d942a-b2f0-4b4f-928c-fcd7a1d88407", "tenant_id": "tenant_a", "agent": "calculator", "model_tier": "small", "routing_reason": "math_pattern | short_question", "latency_ms": 2635, "event": "ask_completed", "timestamp": "2026-12-08T21:32:37.347771Z", "level": "info"}
INFO:     127.0.0.1:60503 - "POST /ask HTTP/1.1" 200 OK
{"component": "docs-agent", "tenant_id": "tenant_a", "tier": "large", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:41.011831Z", "level": "info"}
INFO:     127.0.0.1:60510 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "801c0b09-9bef-487c-b048-911647a0d56a", "tenant_id": "tenant_a", "agent": "docs", "model_tier": "large", "routing_reason": "docs_pattern | long_question", "latency_ms": 6647, "event": "ask_completed", "timestamp": "2026-12-08T21:32:45.609030Z", "level": "info"}
INFO:     127.0.0.1:60508 - "POST /ask HTTP/1.1" 200 OK
{"component": "docs-agent", "tenant_id": "tenant_b", "tier": "small", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:49.286896Z", "level": "info"}
INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1nt": "a2a_request", "timestamp": "2026-12-08T21:32:41.011831Z", "level": "info"}
INFO:     127.0.0.1:60510 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "801c0b09-9bef-487c-b048-911647a0d56a", "tenant_id": "tenant_a", "agent": "docs", "model_tier": "large", "routing_reason": "docs_pattern | long_question", "latency_ms": 6647, "event": "ask_completed", "timestamp": "2026-12-08T21:32:45.609030Z", "level": "info"}
INFO:     127.0.0.1:60508 - "POST /ask HTTP/1.1" 200 OK
{"component": "docs-agent", "tenant_id": "tenant_b", "tier": "small", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:49.286896Z", "level": "info"}
INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1{"component": "orchestrator", "trace_id": "801c0b09-9bef-487c-b048-911647a0d56a", "tenant_id": "tenant_a", "agent": "docs", "model_tier": "large", "routing_reason": "docs_pattern | long_question", "latency_ms": 6647, "event": "ask_completed", "timestamp": "2026-12-08T21:32:45.609030Z", "level": "info"}
INFO:     127.0.0.1:60508 - "POST /ask HTTP/1.1" 200 OK
{"component": "docs-agent", "tenant_id": "tenant_b", "tier": "small", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:49.286896Z", "level": "info"}
INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1tency_ms": 6647, "event": "ask_completed", "timestamp": "2026-12-08T21:32:45.609030Z", "level": "info"}
INFO:     127.0.0.1:60508 - "POST /ask HTTP/1.1" 200 OK
{"component": "docs-agent", "tenant_id": "tenant_b", "tier": "small", "method": "message/send", "event": "a2a_request", "timestamp": "2026-12-08T21:32:49.286896Z", "level": "info"}
INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1nt": "a2a_request", "timestamp": "2026-12-08T21:32:49.286896Z", "level": "info"}
INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1INFO:     127.0.0.1:60516 - "POST / HTTP/1.1" 200 OK
{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1{"component": "orchestrator", "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "tenant_id": "tenant_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-1nt_b", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-12-08T21:32:53.838523Z", "level": "info"}
licy (was large, long_question)", "latency_ms": 6583, "event": "ask_completed", "timestamp": "2026-12-08T21:32:53.838523Z", "level": "info"}
2-08T21:32:53.838523Z", "level": "info"}
INFO:     127.0.0.1:60513 - "POST /ask HTTP/1.1" 200 OK
INFO:     127.0.0.1:60518 - "POST /ask HTTP/1.1" 403 Forbidden
INFO:     127.0.0.1:60520 - "POST /ask HTTP/1.1" 401 Unauthorized
INFO:     127.0.0.1:60522 - "GET /sessions/s1-acme HTTP/1.1" 404 Not Found


# Terminal 2 : 
=== A2A Agent Discovery Cards ===
{
    "name": "docs-agent",
    "description": "Answers questions from internal documentation",
    "url": "http://localhost:8001",
    "version": "0.1.0",
    "capabilities": {
        "streaming": false,
        "pushNotifications": false
    },
    "defaultInputModes": [
        "text/plain"
    ],
    "defaultOutputModes": [
        "text/plain"
    ],
    "skills": [
        {
            "id": "doc-qa",
            "name": "Documentation Q&A",
            "tags": [
                "docs"
            ]
        }
    ]
}
{
    "name": "calculator-agent",
    "description": "Evaluates arithmetic expressions safely",
    "url": "http://localhost:8002",
    "version": "0.1.0",
    "capabilities": {
        "streaming": false,
        "pushNotifications": false
    },
    "defaultInputModes": [
        "text/plain"
    ],
    "defaultOutputModes": [
        "text/plain"
    ],
    "skills": [
        {
            "id": "arithmetic",
            "name": "Arithmetic Calculator",
            "tags": [
                "math"
            ]
        }
    ]
}
=== Scenario 1: tenant_a / short math (s1-acme) ===
{
    "answer": "12 * 7 is 84.",
    "trace": {
        "trace_id": "980d942a-b2f0-4b4f-928c-fcd7a1d88407",
        "tenant_id": "tenant_a",
        "agent": "calculator",
        "model_tier": "small",
        "routing_reason": "math_pattern | short_question",
        "latency_ms": 2635
    }
}
=== Scenario 2: tenant_a / long docs question (s1-acme) ===
{
    "answer": "Based on the provided context:\n\n* **Refund Policy:** Customers can receive a full refund within 30 calendar days of purchase if service usage has not exceeded the starter quota. Enterprise contracts follow the custom SLA schedule in Appendix B. \n* **Support Escalation Procedure:** Escalate priority incidents by opening a ticket in the internal portal with the trace ID, customer ID, and impact severity.\n* **P1 Incident Acknowledgement Timeline:** On-call engineers acknowledge P1 incidents within 15 minutes.\n\n*Note: Specific starter quota limits, detailed Enterprise SLA schedules (beyond referencing Appendix B), and tenant data retention rules are not mentioned in the provided text.*",
    "trace": {
        "trace_id": "801c0b09-9bef-487c-b048-911647a0d56a",
        "tenant_id": "tenant_a",
        "agent": "docs",
        "model_tier": "large",
        "routing_reason": "docs_pattern | long_question",
        "latency_ms": 6647
    }
}
=== Scenario 3: tenant_b / long docs question (s1-beta, policy cap) ===
{
    "answer": "Based on the provided context, here are the details available for your quarterly compliance review:\n\n* **Refund Policy:** A 14-day evaluation refund window is available for standard subscriptions. Custom add-ons are non-refundable once provisioned.\n* **Access Policy / Starter Quota:** Workspace members are restricted to the documentation assistant on the small model tier to control monthly compute spend.\n\nThe provided context **does not contain information** regarding enterprise SLA schedules, P1 incident acknowledgement timelines, or tenant data retention rules.",
    "trace": {
        "trace_id": "ee37f81b-597c-4524-b56f-e783174481cd",
        "tenant_id": "tenant_b",
        "agent": "docs",
        "model_tier": "small",
        "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)",      
        "latency_ms": 6583
    }
}
=== Scenario 4: tenant_b / math question (403 authorization) ===
{
    "detail": "agent 'calculator' not allowed for tenant 'tenant_b'"
}
=== Scenario 5: unknown API key (401 authentication) ===
{
    "detail": "Invalid API key"
}
=== Scenario 6: tenant_b reads tenant_a session s1-acme (404 anti-leak) ===
{
    "detail": "Session not found"
}
=== Scenario 7: physical filesystem isolation ===
runtime/:
tenant_a  tenant_b

runtime/tenant_a:
sessions

runtime/tenant_a/sessions:
s1-acme.jsonl

runtime/tenant_b:
sessions

runtime/tenant_b/sessions:
s1-beta.jsonl
--- runtime/tenant_a/sessions/s1-acme.jsonl ---
{"trace_id": "980d942a-b2f0-4b4f-928c-fcd7a1d88407", "timestamp": "2026-12-08T21:32:37.340795+00:00", "tenant_id": "tenant_a", "user_id": "alice", "session_id": "s1-acme", "question": "How much is 12 * 7?", "answer": "12 * 7 is 84.", "agent": "calculator", "model_tier": "small", "routing_reason": "math_pattern | short_question", "latency_ms": 2635}
{"trace_id": "801c0b09-9bef-487c-b048-911647a0d56a", "timestamp": "2026-12-08T21:32:45.600993+00:00", "tenant_id": "tenant_a", "user_id": "alice", "session_id": "s1-acme", "question": "Please explain the refund policy and support escalation procedure in complete detail, including starter quota limits, enterprise SLA schedules, P1 incident acknowledgement timelines, and tenant data retention rules for our quarterly compliance review.", "answer": "Based on the provided context:\n\n* **Refund Policy:** Customers can receive a full refund within 30 calendar days of purchase if service usage has not exceeded the starter quota. Enterprise contracts follow the custom SLA schedule in Appendix B. \n* **Support Escalation Procedure:** Escalate priority incidents by opening a ticket in the internal portal with the trace ID, customer ID, and impact severity.\n* **P1 Incident Acknowledgement Timeline:** On-call engineers acknowledge P1 incidents within 15 minutes.\n\n*Note: Specific starter quota limits, detailed Enterprise SLA schedules (beyond referencing Appendix B), and tenant data retention rules are not mentioned in the provided text.*", "agent": "docs", "model_tier": "large", "routing_reason": "docs_pattern | long_question", "latency_ms": 6647}
--- runtime/tenant_b/sessions/s1-beta.jsonl ---
{"trace_id": "ee37f81b-597c-4524-b56f-e783174481cd", "timestamp": "2026-12-08T21:32:53.833531+00:00", "tenant_id": "tenant_b", "user_id": "bob", "session_id": "s1-beta", "question": "Please explain the refund policy and support escalation procedure in complete detail, including starter quota limits, enterprise SLA schedules, P1 incident acknowledgement timelines, and tenant data retention rules for our quarterly compliance review.", "answer": "Based on the provided context, here are the details available for your quarterly compliance review:\n\n* **Refund Policy:** A 14-day evaluation refund window is available for standard subscriptions. Custom add-ons are non-refundable once provisioned.\n* **Access Policy / Starter Quota:** Workspace members are restricted to the documentation assistant on the small model tier to control monthly compute spend.\n\nThe provided context **does not contain information** regarding enterprise SLA schedules, P1 incident acknowledgement timelines, or tenant data retention rules.", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583}

Scenario | Expected              | Got                   | Pass
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
available for your quarterly compliance review:\n\n* **Refund Policy:** A 14-day evaluation refund window is available for standard subscriptions. Custom add-ons are non-refundable once provisioned.\n* **Access Policy / Starter Quota:** Workspace members are restricted to the documentation assistant on the small model tier to control monthly compute spend.\n\nThe provided context **does not contain information** regarding enterprise SLA schedules, P1 incident acknowledgement timelines, or tenant data retention rules.", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583}

Scenario | Expected              | Got                   | Pass
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
* **Access Policy / Starter Quota:** Workspace members are restricted to the documentation assistant on the small model tier to control monthly compute spend.\n\nThe provided context **does not contain information** regarding enterprise SLA schedules, P1 incident acknowledgement timelines, or tenant data retention rules.", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583}

Scenario | Expected              | Got                   | Pass
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
n information** regarding enterprise SLA schedules, P1 incident acknowledgement timelines, or tenant data retention rules.", "agent": "docs", "model_tier": "small", "routing_reason": "docs_pattern | capped_by_tenant_policy (was large, long_question)", "latency_ms": 6583}

Scenario | Expected              | Got                   | Pass
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
Scenario | Expected              | Got                   | Pass
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
---------+-----------------------+-----------------------+-----
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
1        | 200/calc/small        | 200/calculator/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
2        | 200/docs/large        | 200/docs/large | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
3        | 200/docs/small/capped | 200/docs/small | ✅
4        | 403                   | 403                   | ✅
5        | 401                   | 401                   | ✅
6        | 404                   | 404                   | ✅
7        | disjoint files        | disjoint              | ✅
All 7 scenarios passed.