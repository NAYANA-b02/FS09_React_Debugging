# AI Knowledge-Base Search – Evaluation Sheet

## 1. Objective

To evaluate the relevance of similar resolved support tickets returned by the AI Knowledge-Base Search feature.

## 2. Evaluation Results

| No. | Test query | Expected ticket | Evaluation |
|---:|---|---|---|
| 1 | I cannot log into my account | T001 | Passed |
| 2 | I forgot my password and did not receive a reset email | T002 | Passed |
| 3 | My payment failed but money was deducted | T003 | Passed |
| 4 | I cancelled my order but haven't received my refund | T004 | Passed |
| 5 | The mobile app crashes when I open the dashboard | T005 | Passed |
| 6 | My order has not arrived on time | T006 | Passed |
| 7 | I received the wrong product | T007 | Passed |
| 8 | I cannot upload a document to my account | T008 | Passed |
| 9 | My account is locked after several login attempts | T009 | Passed |
| 10 | I was charged twice for one purchase | T010 | Passed |

## 3. Evaluation Summary

- Total queries tested: 10
- Queries passed: 10
- Queries failed: 0
- Overall pass rate: 100%

The expected relevant ticket appeared within the top three suggestions for all ten manually tested queries.

## 4. Conclusion

The AI Knowledge-Base Search feature successfully retrieved relevant resolved support tickets for all ten test queries. The results demonstrate that the embedding-based similarity search can identify previously resolved issues for new customer queries.