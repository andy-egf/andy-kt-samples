# /// script
# requires-python = "<3.13"
# dependencies = [
#   "apache-beam[gcp]",
#   "pip",  # uv envs omit pip; Beam's Dataflow stager calls `pip freeze` to stage worker dependencies
# ]
# ///

import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
from sample_beam_modules.transforms import to_record

BQ_TABLE = "egfl-main:dwh_stage.sample"
BQ_SCHEMA = {
    "fields": [
        {"name": "number", "type": "INTEGER"},
        {"name": "name",   "type": "STRING"},
    ]
}

def main():
    options = PipelineOptions()

    with beam.Pipeline(options=options) as p:
        (
            p
            | "Create"        >> beam.Create(range(1, 101))
            | "ToRecord"      >> beam.Map(to_record)
            | "WriteToBigQuery" >> beam.io.WriteToBigQuery(
                BQ_TABLE,
                schema=BQ_SCHEMA,
                write_disposition=beam.io.BigQueryDisposition.WRITE_TRUNCATE,
                create_disposition=beam.io.BigQueryDisposition.CREATE_IF_NEEDED,
            )
        )

if __name__ == "__main__":
    main()
