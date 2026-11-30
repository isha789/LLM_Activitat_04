
import argparse
import sys
from ollama import generate


def main():
    parser = argparse.ArgumentParser(
        description="Ollama test"
    )
    parser.add_argument(
        "prompt", nargs="?", type=str,
        help="Prompt"
    )
    parser.add_argument(
        "--vegades", type=int, default=5,
        help="Repetitions"
    )
    parser.add_argument(
        "--temperature", type=float, default=1.0,
        help="Temperature"
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="Seed"
    )
    parser.add_argument(
        "--top_k", type=int, default=None,
        help="Top k"
    )
    parser.add_argument(
        "--top_p", type=float, default=None,
        help="Top p"
    )
    parser.add_argument(
        "--num_predict", type=int, default=None,
        help="Num predict"
    )
    parser.add_argument(
        "--num_ctx", type=int, default=None,
        help="Number of context"
    )
    parser.add_argument(
        "--fitxer", type=str, default=None,
        help="Path to file"
    )
    parser.add_argument(
        "--model", type=str, default="gemma3:4b",
        help="Model"
    )

    if len(sys.argv) == 1:
        parser.print_help()
        return

    args = parser.parse_args()

    if args.fitxer is not None:
        try:
            with open(args.fitxer,
                      encoding="utf-8") as f:
                prompt = f.read()
        except OSError as e:
            print(f"Error reading file: {e}")
            return
    else:
        prompt = args.prompt

    if not prompt:
        parser.print_help()
        return

    if args.fitxer is not None:
        print(f"File: {args.fitxer}")
    else:
        print(f"Prompt: {prompt}")

    print(f"model: {args.model}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")

    options = {"temperature": args.temperature}

    for key in (
        "seed", "top_k", "top_p",
        "num_predict", "num_ctx"
    ):
        value = getattr(args, key)
        if value is not None:
            print(f"{key}: {value}")
            options[key] = value

    for i in range(1, args.vegades + 1):
        try:
            r = generate(
                model=args.model,
                prompt=prompt,
                options=options
            )

            print(f"{i}. {r['response'].strip()}")

            tokens = r["eval_count"]
            duration = r["eval_duration"]
            input_tokens = r["prompt_eval_count"]

            print(f"{i}. Tokens: {tokens}")
            print(f"{i}. Input tokens: {input_tokens}")

            if duration is not None and duration > 0:
                speed = tokens / duration * 1e9
                print(f"{i}. Tokens/s: {speed:.2f}")
            else:
                print(f"{i}. Tokens/s: N/A")

        except Exception as e:
            print(f"Error generating response: {e}")
            return


if __name__ == "__main__":
    main()
