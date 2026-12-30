
"""
Gmail Intelligent Email Assistant
All Tools - Performance and Execution Test

Flow:
1. Load Ollama with all 9 tools.
2. Ask Ollama to select the appropriate tool.
3. Execute the selected Python tool.
4. Measure execution time.

All Gmail operations are read-only.
"""

import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError

from src.agent.llm_config import (
    get_llm_with_tools,
    available_tools
)


# Maximum time allowed for Ollama tool selection
LLM_TIMEOUT = 60


def test_all_tools():

    total_start = time.perf_counter()

    print("\nGMAIL AI AGENT - TOOL EXECUTION TEST", flush=True)
    print("=" * 55, flush=True)

    # --------------------------------------------------
    # STEP 1: Prepare tools
    # --------------------------------------------------

    tool_map = {
        tool.name: tool
        for tool in available_tools
    }

    print("Available tools:", len(tool_map), flush=True)

    # User request
    user_query = "any mail from naukri."

    print("\nUser question:", user_query, flush=True)

    # --------------------------------------------------
    # STEP 2: Load LLM with tools
    # --------------------------------------------------

    print("\nA: Loading LLM with all tools...", flush=True)

    initialization_start = time.perf_counter()

    try:
        llm = get_llm_with_tools()

    except Exception as error:
        print("LLM initialization failed:", error, flush=True)
        return

    initialization_time = time.perf_counter() - initialization_start

    print("B: LLM loaded successfully.", flush=True)
    print(
        "Initialization time:",
        round(initialization_time, 2),
        "seconds",
        flush=True
    )

    # --------------------------------------------------
    # STEP 3: Ask Ollama to select a tool
    # --------------------------------------------------

    print("\nC: Sending request to Ollama...", flush=True)

    selection_start = time.perf_counter()

    executor = ThreadPoolExecutor(max_workers=1)

    future = executor.submit(llm.invoke, user_query)

    try:
        response = future.result(timeout=LLM_TIMEOUT)

    except TimeoutError:
        print(
            f"\nOllama did not respond within {LLM_TIMEOUT} seconds.",
            flush=True
        )
        print("Tool selection timed out.", flush=True)
        return

    except Exception as error:
        print("\nOllama request failed:", error, flush=True)
        return

    finally:
        # Do not wait for a stuck request after a timeout.
        executor.shutdown(wait=False, cancel_futures=True)

    selection_time = time.perf_counter() - selection_start

    print("\nD: Ollama response received!", flush=True)

    print(
        "Tool selection time:",
        round(selection_time, 2),
        "seconds",
        flush=True
    )

    # --------------------------------------------------
    # STEP 4: Check selected tool
    # --------------------------------------------------

    if not response.tool_calls:

        print("\nNo tool was selected.", flush=True)
        print("Model response:", response.content, flush=True)
        return

    # --------------------------------------------------
    # STEP 5: Execute selected tool
    # --------------------------------------------------

    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        print("\nSelected tool:", tool_name, flush=True)
        print("Arguments:", tool_args, flush=True)

        selected_tool = tool_map.get(tool_name)

        if selected_tool is None:
            print("Selected tool was not found.", flush=True)
            continue

        print("\nExecuting selected Python tool...", flush=True)

        execution_start = time.perf_counter()

        try:
            result = selected_tool.invoke(tool_args)

            execution_time = time.perf_counter() - execution_start

            print("\nTool execution successful!", flush=True)

            print(
                "Tool execution time:",
                round(execution_time, 2),
                "seconds",
                flush=True
            )

            # Display metadata only.
            if isinstance(result, (list, tuple)):

                print("Result type: List", flush=True)
                print("Number of records:", len(result), flush=True)

            elif isinstance(result, dict):

                print("Result type: Dictionary", flush=True)
                print("Result fields:", list(result.keys()), flush=True)

            else:

                print(
                    "Result type:",
                    type(result).__name__,
                    flush=True
                )

        except Exception as error:

            print("\nTool execution failed:", error, flush=True)

    # --------------------------------------------------
    # STEP 6: Final performance report
    # --------------------------------------------------

    total_time = time.perf_counter() - total_start

    print("\n" + "=" * 55, flush=True)
    print("PERFORMANCE REPORT", flush=True)
    print("=" * 55, flush=True)

    print(
        "LLM initialization:",
        round(initialization_time, 2),
        "seconds",
        flush=True
    )

    print(
        "Tool selection:",
        round(selection_time, 2),
        "seconds",
        flush=True
    )

    print(
        "Total execution:",
        round(total_time, 2),
        "seconds",
        flush=True
    )

    print("\nTest completed.", flush=True)


if __name__ == "__main__":
    test_all_tools()
