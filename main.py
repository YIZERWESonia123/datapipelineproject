import argparse

def main():
    parser = argparse.ArgumentParser(
        description="DataPipelineProject: AI/ML Data & Annotation Pipeline System"
    )

    parser.add_argument(
        "command",
        choices=["hello", "ingest", "process", "train", "report"],
        help="Command to run"
    )

    args = parser.parse_args()

    if args.command == "hello":
        print("DataPipelineProject is running successfully 🚀")
    elif args.command == "ingest":
        print("Ingesting data into pipeline...")
    elif args.command == "process":
        print("Processing data...")
    elif args.command == "train":
        print("Training ML model...")
    elif args.command == "report":
        print("Generating report...")


if __name__ == "__main__":
    main()