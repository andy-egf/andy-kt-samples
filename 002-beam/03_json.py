# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "apache-beam",
# ]
# ///

import json
import apache_beam as beam

def to_record(x):
    return {"value": x, "square": x * x}

def main():
    with beam.Pipeline() as p:
        (
            p
            | "Create"    >> beam.Create([1, 2, 3, 4, 5])
            | "ToRecord"  >> beam.Map(to_record)
            | "ToJson"    >> beam.Map(json.dumps)
            | "Write"     >> beam.io.WriteToText("output.json", shard_name_template="")
        )

if __name__ == "__main__":
    main()
