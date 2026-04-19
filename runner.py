def clean_code(code: str) -> str:
    """Remove markdown formatting like ```python ... ```"""
    code = code.strip()

    # Remove triple backticks
    if code.startswith("```"):
        parts = code.split("```")
        if len(parts) >= 2:
            code = parts[1]

    # Remove 'python' if present
    code = code.strip()
    if code.startswith("python"):
        code = code[len("python"):]

    return code.strip()


def run_tests(code: str, test_cases: list) -> dict:
    namespace = {}
    results = []

    # ✅ Safe but usable sandbox
    safe_globals = {
        "__builtins__": {
            "len": len,
            "range": range,
            "str": str,
            "int": int,
            "set": set,
            "list": list,
            "dict": dict,
            "max": max,
            "min": min,
            "abs": abs,
            "enumerate": enumerate,
        }
    }

    try:
        cleaned_code = clean_code(code)

        # 🔍 Debug print (very useful)
        print("🔧 Cleaned code:\n", cleaned_code)

        exec(cleaned_code, safe_globals, namespace)

    except Exception as e:
        return {"error": f"Execution error: {str(e)}", "passed": 0, "total": len(test_cases)}

    # Find function
    func = None
    for name, obj in namespace.items():
        if callable(obj):
            func = obj
            break

    if not func:
        return {"error": "No function found", "passed": 0, "total": len(test_cases)}

    passed = 0

    for inp, expected in test_cases:
        try:
            output = func(*inp)
            is_pass = output == expected

            if is_pass:
                passed += 1

            results.append({
                "input": inp,
                "expected": expected,
                "got": output,
                "pass": is_pass
            })

        except Exception as e:
            results.append({
                "input": inp,
                "error": str(e),
                "pass": False
            })

    return {
        "passed": passed,
        "total": len(test_cases),
        "results": results
    }
