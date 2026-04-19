from llm import generate_code
from runner import run_tests
from problems import PROBLEMS

MAX_RETRIES = 3

def run_agent():
    print("🚀 Starting Mini Agentic Code Verifier\n")
    total_passed = 0
    total_tests = 0
    
    for problem in PROBLEMS:
        print("=" * 60)
        print(f"PROBLEM: {problem['name']}")
        print(f"Description: {problem['description']}")
        print("-" * 60)

        success = False
        feedback = ""

        for attempt in range(1, MAX_RETRIES + 1):
            print(f"\n🔄 Attempt {attempt}/{MAX_RETRIES} → Generating code...")
            
            code = generate_code(problem["description"], feedback)
            print(f"Generated function:\n{code}\n")
            
            result = run_tests(code, problem["tests"])

            if "error" in result:
                print(f"❌ ERROR: {result['error']}")
                feedback = result["error"]
            else:
                p = result["passed"]
                t = result["total"]
                total_passed += p
                total_tests += t
                print(f"📊 Result: {p}/{t} tests passed")

                for r in result["results"]:
                    status = "✅ PASS" if r["pass"] else "❌ FAIL"
                    print(f"   {status} | Input: {r['input']} → Expected: {r.get('expected')} | Got: {r.get('got', 'ERROR')}")

                if p == t:
                    print(f"\n🎉 SUCCESS! VERIFIED after {attempt} attempt(s)")
                    success = True
                    break
                else:
                    feedback = f"""
                    Failed tests:
                    {[r for r in result['results'] if not r['pass']]}
                    """
                      
                    print(f"   Retrying with feedback...\n")

        if not success:
            print(f"\n💥 FAILED after {MAX_RETRIES} attempts")
    print("\n📈 OVERALL PERFORMANCE")
    print(f"Accuracy: {total_passed}/{total_tests} = {total_passed/total_tests:.2f}")
if __name__ == "__main__":
    run_agent()
