import pandas as pd
from datetime import datetime
import asyncio
import os
from evaluation.test_cases import TEST_CASES
from app.generator import generate_email_async
from evaluation.metrics import (
    fact_recall_score,
    tone_score,
    conciseness_score,
    similarity_score
)


async def run_experiment(version):
    results = []

    for i, case in enumerate(TEST_CASES):
        print(f"\n Running Case {i}: {case['intent']}")

        try:
            email = await generate_email_async(
                case["intent"],
                case["facts"],
                case["tone"],
                version
            )

            print("Generated Email:\n", email)

            if not email or "Error" in email:
                print(" Skipping due to error")
                continue

            fact = fact_recall_score(case["facts"], email)
            tone = tone_score(email, case["tone"])
            conc = conciseness_score(email)
            sim = similarity_score(case["reference"], email)

            
            overall = (fact + tone + conc + sim) / 4

        except Exception as e:
            print(f" Error in case {i}: {e}")
            continue

        results.append({
            "case": i,
            "fact_score": fact,
            "tone_score": tone,
            "conciseness": conc,
            "similarity": sim,
            "overall": overall
        })

    if not results:
        print(" No successful results. Check generator/API.")
        return

    df = pd.DataFrame(results)

    
    os.makedirs("experiments", exist_ok=True)

    filename = f"experiments/{version}_{datetime.now().strftime('%H%M%S')}.csv"
    df.to_csv(filename, index=False)

    print("\n Average Scores:")
    print(df.mean(numeric_only=True))

    
    print("\n Overall Average Score:")
    print(df["overall"].mean())

    return df



if __name__ == "__main__":
    asyncio.run(run_experiment("v1"))