# Practice questions (20)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Foundation] Reconciliation

**Question.** A population has 10000 rows and 9970 distinct trade_id values. The story you were told is 'duplicate surplus'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 30, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 10000 rows and 9970 distinct trade_id values, a group-by having count > 1 is the next query. The label 'duplicate surplus' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0002. [Foundation] Reconciliation

**Question.** A population has 8200 rows and 8200 distinct trade_id values. The story you were told is 'keys unique'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 0, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 8200 rows and 8200 distinct trade_id values, a group-by having count > 1 is the next query. The label 'keys unique' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0003. [Foundation] Reconciliation

**Question.** A population has 500 rows and 480 distinct position_id values. The story you were told is 'duplicate or null mix'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 20, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by position_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 500 rows and 480 distinct position_id values, a group-by having count > 1 is the next query. The label 'duplicate or null mix' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0004. [Foundation] Reconciliation

**Question.** A population has 100 rows and 100 distinct book_id values. The story you were told is 'one row per book'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 0, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by book_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 100 rows and 100 distinct book_id values, a group-by having count > 1 is the next query. The label 'one row per book' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0005. [Foundation] Reconciliation

**Question.** A population has 2501 rows and 2500 distinct trade_id values. The story you were told is 'one extra row'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 1, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 2501 rows and 2500 distinct trade_id values, a group-by having count > 1 is the next query. The label 'one extra row' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0006. [Foundation] Reconciliation

**Question.** A population has 0 rows and 0 distinct trade_id values. The story you were told is 'empty population'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 0, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 0 rows and 0 distinct trade_id values, a group-by having count > 1 is the next query. The label 'empty population' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0007. [Foundation] Reconciliation

**Question.** A population has 9996 rows and 9996 distinct trade_id values. The story you were told is 'accepted file'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 0, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 9996 rows and 9996 distinct trade_id values, a group-by having count > 1 is the next query. The label 'accepted file' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0008. [Foundation] Reconciliation

**Question.** A population has 105 rows and 100 distinct trade_id values. The story you were told is 'five extra copies'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 5, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 105 rows and 100 distinct trade_id values, a group-by having count > 1 is the next query. The label 'five extra copies' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0009. [Foundation] Reconciliation

**Question.** A population has 3 rows and 1 distinct trade_id values. The story you were told is 'versions of one trade'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 2, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 3 rows and 1 distinct trade_id values, a group-by having count > 1 is the next query. The label 'versions of one trade' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0010. [Foundation] Reconciliation

**Question.** A population has 400000 rows and 399999 distinct trade_id values. The story you were told is 'one duplicate in a large file'. What can you say, and what can you not say yet?

**Answer.** The duplicate surplus is 1, which is rows minus distinct keys. If the surplus is zero, the key is unique only if there are no nulls that COUNT DISTINCT dropped. COUNT DISTINCT ignores nulls, so I still check null keys separately. I cannot name the bad keys or the amount impact until I group by trade_id and list counts greater than 1, and until I sum notional on those rows.

**Real example.** For 400000 rows and 399999 distinct trade_id values, a group-by having count > 1 is the next query. The label 'one duplicate in a large file' is a hypothesis, not the evidence.

**Follow-up.** How would a null key change your reading of a zero surplus?

## Q0011. [Practical] Reconciliation

**Question.** Source amount 2500000.50 and target amount 2498800.50 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 1200.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('2500000.50') - Decimal('2498800.50') = 1200.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0012. [Practical] Reconciliation

**Question.** Source amount 100.00 and target amount 100.01 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is -0.01. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is True. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('100.00') - Decimal('100.01') = -0.01. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0013. [Practical] Reconciliation

**Question.** Source amount 100.00 and target amount 100.02 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is -0.02. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('100.00') - Decimal('100.02') = -0.02. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0014. [Practical] Reconciliation

**Question.** Source amount -2200000.00 and target amount 2200000.00 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is -4400000.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('-2200000.00') - Decimal('2200000.00') = -4400000.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0015. [Practical] Reconciliation

**Question.** Source amount 0.00 and target amount 0.00 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 0.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is True. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('0.00') - Decimal('0.00') = 0.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0016. [Practical] Reconciliation

**Question.** Source amount 80.00 and target amount 100.00 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is -20.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('80.00') - Decimal('100.00') = -20.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0017. [Practical] Reconciliation

**Question.** Source amount 1000.00 and target amount 980.00 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 20.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('1000.00') - Decimal('980.00') = 20.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0018. [Practical] Reconciliation

**Question.** Source amount 10.00 and target amount 10.00 are on a matched key. Tolerance is 0.00. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 0.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is True. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('10.00') - Decimal('10.00') = 0.00. Compare that with tolerance 0.00.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0019. [Practical] Reconciliation

**Question.** Source amount 300.00 and target amount 0.00 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 300.00. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is False. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('300.00') - Decimal('0.00') = 300.00. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?

## Q0020. [Practical] Reconciliation

**Question.** Source amount 0.004 and target amount 0.000 are on a matched key. Tolerance is 0.01. Does the amount rule pass, and what else must be true?

**Answer.** The signed difference is 0.004. The amount rule passes on this matched key only when the absolute difference is within tolerance, which is True. This says nothing about other keys, nulls, or population completeness. If this key were missing, the population rule would fail even if the difference looked small. I compute the difference with Decimal from the original text, not with float.

**Real example.** Decimal('0.004') - Decimal('0.000') = 0.004. Compare that with tolerance 0.01.

**Follow-up.** Would you page a human for this single key if the rest of the file tied?
