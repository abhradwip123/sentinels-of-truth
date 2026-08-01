from agents.alpha import investigate_claim


test_state = {
    "claim": "India has won the FIFA World Cup."
}


result = investigate_claim(test_state)


print("\nAGENT ALPHA VERIFICATION REPORT\n")

print("Claim:")
print(test_state["claim"])

print("\nVerification Status:")
print(result["verification_status"])

print("\nConfidence:")
print(result["confidence"])

print("\nReasoning:")
print(result["reasoning"])

print("\nSources:")

for source in result["sources"]:

    print(f"- {source['title']}")

    print(f"  {source['url']}")