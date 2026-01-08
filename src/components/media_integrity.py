# class MediaIntegrityAnalysis:
#     """
#     This class analyzes media integrity based on
#     prediction confidence and assigns a trust level.
#     """

#     def __init__(self):
#         pass

#     def analyze(self, prediction, confidence):
#         """
#         Analyze integrity of the news article

#         Args:
#             prediction (str): FAKE or REAL
#             confidence (float): Confidence percentage

#         Returns:
#             dict: Integrity analysis result
#         """

#         if prediction == "FAKE":
#             if confidence >= 90:
#                 risk_level = "HIGH RISK"
#                 trust_level = "VERY LOW"
#             elif confidence >= 70:
#                 risk_level = "MODERATE RISK"
#                 trust_level = "LOW"
#             else:
#                 risk_level = "LOW RISK"
#                 trust_level = "UNCERTAIN"

#         else:  # REAL news
#             if confidence >= 90:
#                 risk_level = "VERY LOW RISK"
#                 trust_level = "VERY HIGH"
#             elif confidence >= 70:
#                 risk_level = "LOW RISK"
#                 trust_level = "HIGH"
#             else:
#                 risk_level = "UNCERTAIN"
#                 trust_level = "MODERATE"

#         return {
#             "prediction": prediction,
#             "confidence": confidence,
#             "trust_level": trust_level,
#             "risk_level": risk_level
#         }
 

# class MediaIntegrityAnalysis:
#     """
#     Media Integrity Analysis based on prediction confidence.
#     Adjusted thresholds for realistic credibility assessment.
#     """

#     def analyze(self, prediction, confidence):
#         confidence = float(confidence)

#         # ---------------- FAKE NEWS ----------------
#         if prediction == "FAKE":
#             if confidence >= 85:
#                 risk_level = "HIGH RISK"
#                 trust_level = "VERY LOW"
#             elif confidence >= 65:
#                 risk_level = "MODERATE RISK"
#                 trust_level = "LOW"
#             else:
#                 risk_level = "UNCERTAIN"
#                 trust_level = "UNCERTAIN"

#         # ---------------- REAL NEWS ----------------
#         else:  # REAL
#             if confidence >= 85:
#                 risk_level = "VERY LOW RISK"
#                 trust_level = "VERY HIGH"
#             elif confidence >= 65:
#                 risk_level = "LOW RISK"
#                 trust_level = "HIGH"
#             else:
#                 risk_level = "UNCERTAIN"
#                 trust_level = "MODERATE"

#         return {
#             "prediction": prediction,
#             "confidence": round(confidence, 2),
#             "trust_level": trust_level,
#             "risk_level": risk_level
#         }


class MediaIntegrityAnalysis:
    def analyze(self, prediction, confidence):

        confidence = float(confidence)

        if prediction == "REAL":
            if confidence >= 75:
                trust = "HIGH TRUST"
                risk = "LOW RISK"
            elif confidence >= 55:
                trust = "MEDIUM TRUST"
                risk = "MEDIUM RISK"
            else:
                trust = "LOW TRUST"
                risk = "MEDIUM RISK"

        else:  # FAKE
            if confidence >= 75:
                trust = "LOW TRUST"
                risk = "HIGH RISK"
            elif confidence >= 55:
                trust = "MEDIUM TRUST"
                risk = "MEDIUM RISK"
            else:
                trust = "MEDIUM TRUST"
                risk = "LOW RISK"

        return {
            "prediction": prediction,
            "confidence": round(confidence, 2),
            "trust_level": trust,
            "risk_level": risk
        }
