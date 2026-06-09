import argparse
import time
import sys

from agentbench.scorer import AgentAdapter, run_benchmark
from agentbench.reporter import print_report
from agentbench.server import start_server, check_benchmark
from agentbench.tasks import ALL_TASKS


def main():
    parser = argparse.ArgumentParser(description="AgentBench — Browser Agent Benchmark")
    parser.add_argument("--agent", "-a", default="dex", help="Agent name (default: dex)")
    parser.add_argument("--port", "-p", type=int, default=8765, help="Server port (default: 8765)")
    parser.add_argument("--host", default="127.0.0.1", help="Server host (default: 127.0.0.1)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed output")
    args = parser.parse_args()

    base_url = f"http://{args.host}:{args.port}"

    print(f"Starting AgentBench server on {base_url} ...")
    server, thread = start_server(args.host, args.port)
    time.sleep(0.5)
    print(f"Benchmark pages: {base_url}/")
    print()

    def run_task(task):
        return check_benchmark(base_url, task.slug)

    agent = AgentAdapter.from_lambda(name=args.agent, endpoint=base_url, fn=run_task)
    result = run_benchmark(agent)

    print_report(result)

    if args.verbose:
        for t in result.tasks:
            print(f"\n  [{t.slug}] {t.details}", file=sys.stderr)

    server.shutdown()
    sys.exit(0 if result.percentage >= 50 else 1)


if __name__ == "__main__":
    main()
