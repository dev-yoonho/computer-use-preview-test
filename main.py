# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
import argparse
import os

from pathlib import Path
from dotenv import load_dotenv
from agent import BrowserAgent
from computers import BrowserbaseComputer, PlaywrightComputer

load_dotenv(Path(__file__).resolve().parent / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


PLAYWRIGHT_SCREEN_SIZE = (1440, 900)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the browser agent with a query.")
    parser.add_argument(
        "--query",
        type=str,
        help="The query for the browser agent to execute.",
    )

    parser.add_argument(
        "--env",
        type=str,
        choices=("playwright", "browserbase"),
        default="playwright",
        help="The computer use environment to use.",
    )
    parser.add_argument(
        "--initial_url",
        type=str,
        default="https://duckduckgo.com",
        help="The inital URL loaded for the computer (default: DuckDuckGo).",
    )
    parser.add_argument(
        "--highlight_mouse",
        action="store_true",
        default=False,
        help="If possible, highlight the location of the mouse.",
    )
    parser.add_argument(
        "--keep_browser_open",
        action="store_true",
        help="Pause before closing the browser so you can inspect the final state.",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Allow entering consecutive queries within the same browser session.",
    )
    parser.add_argument(
        "--model",
        default='gemini-2.5-computer-use-preview-10-2025',
        help="Set which main model to use.",
    )
    args = parser.parse_args()

    initial_query = args.query
    if not initial_query:
        if args.interactive:
            try:
                initial_query = input(
                    "Enter a query for the browser agent (leave blank to exit): "
                ).strip()
            except EOFError:
                return 0
            if not initial_query:
                print("No query provided. Exiting.")
                return 0
        else:
            parser.error("--query is required unless --interactive is used.")
    args.query = initial_query

    if args.env == "playwright":
        env = PlaywrightComputer(
            screen_size=PLAYWRIGHT_SCREEN_SIZE,
            initial_url=args.initial_url,
            highlight_mouse=args.highlight_mouse,
        )
    elif args.env == "browserbase":
        env = BrowserbaseComputer(
            screen_size=PLAYWRIGHT_SCREEN_SIZE,
            initial_url=args.initial_url
        )
    else:
        raise ValueError("Unknown environment: ", args.env)

    with env as browser_computer:
        agent = BrowserAgent(
            browser_computer=browser_computer,
            query=args.query,
            model_name=args.model,
        )

        while True:
            agent.agent_loop()

            if not args.interactive:
                break

            try:
                next_instruction = input(
                    "Enter the next instruction for the agent "
                    "(type 'exit' to finish): "
                ).strip()
            except EOFError:
                break

            if not next_instruction or next_instruction.lower() in {"exit", "quit"}:
                break

            agent.add_user_instruction(next_instruction)

        if args.keep_browser_open:
            print("Browser session paused. Press Enter to close and exit.")
            input()
    return 0


if __name__ == "__main__":
    main()
