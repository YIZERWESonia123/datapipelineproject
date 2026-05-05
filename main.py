import argparse
from datapipelineproject.ingestion.ingest import ingest_data
from datapipelineproject.processing.process import process_data

def main():
    parser = argparse.ArgumentParser(
        description="DataPipelineProject: AI/ML Pipeline System"
    )

    parser.add_argument(
        "command",
        choices=["hello", "ingest", "process", "train", "report"]
    )

    parser.add_argument(
        "--file",
        type=str,
        help="Path to input file"
    )

    args = parser.parse_args()

    if args.command == "hello":
        print("DataPipelineProject is running 🚀")

    elif args.command == "ingest":
        if not args.file:
            print("⚠️ Please provide --file")
        else:
            ingest_data(args.file)

    elif args.command == "process":
        if not args.file:
            print("⚠️ Please provide --file")
        else:
            process_data(args.file)

    elif args.command == "train":
        print("Training model...")

    elif args.command == "report":
        print("Generating report...")


if __name__ == "__main__":
    main()