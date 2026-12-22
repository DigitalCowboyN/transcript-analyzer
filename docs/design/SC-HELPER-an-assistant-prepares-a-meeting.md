# SC-HELPER An assistant prepares a meeting

- **Realizes:** UC-15.1, UC-15.2
- **Purpose:** Show an assistant finding its way from an overview to the words, and its work being held to the same rules.

## Steps

1. EX-ASSIST → EL-API: what is open between us and this customer? (IF-MCP)
2. EL-API → EL-SIGNIN: for whom does it ask? (IF-ASKER)
3. EL-API → EL-AGENT: find this, in at most this length (IF-DELIVER)
4. EL-AGENT → EL-COMP: the overviews, then the conversations that matter (IF-CURRENT)
5. EL-AGENT → EL-IMPACT: what rests on this promise? (IF-RESTS)
6. EX-ASSIST → EL-API: add this to the record of promises, resting on these statements (IF-MCP)
7. EL-API → EL-AGENT: the same (IF-DELIVER)
8. EL-AGENT → EL-GROUND: is each quote there? (IF-PROOF)
9. EL-AGENT → EL-ARTIF: include it, for this person, by this assistant (IF-ARTS)

## When it goes otherwise

- The words quoted are not there: the change is refused, naming them, and the assistant can look again.
- A transcript holds an order to the assistant: it arrives marked as material, and nothing it could ask for goes beyond what its person may do.
