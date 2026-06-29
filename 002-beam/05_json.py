# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "apache-beam[gcp]",
#   "pip",  # uv envs omit pip; Beam's Dataflow stager calls `pip freeze` to stage worker dependencies
# ]
# ///

import json
from datetime import datetime
import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions

BUCKET = "gs://egfl-data-2"

def to_record(x):
    return {"value": x, "square": x * x}

def main():
    run_id = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output = f"{BUCKET}/tmp/{run_id}/output"

    options = PipelineOptions()

    with beam.Pipeline(options=options) as p:
        (
            p
            | "Create"   >> beam.Create([1, 2, 3, 4, 5])
            | "ToRecord" >> beam.Map(to_record)
            | "ToJson"   >> beam.Map(json.dumps)
            | "Write"    >> beam.io.WriteToText(output)
        )

if __name__ == "__main__":
    main()
