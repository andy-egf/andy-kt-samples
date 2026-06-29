# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "apache-beam",
# ]
# ///

import apache_beam as beam
import apache_beam.transforms.combiners as combiners

def greet(n):
    return f"hello {n}"

def main():
    with beam.Pipeline() as p:
        (
            p
            | "Create"    >> beam.Create(range(1, 101))
            | "Greet"     >> beam.Map(greet)
            | "LastAlpha" >> combiners.Top.Largest(1)
            | "Unwrap"    >> beam.FlatMap(lambda x: x)
            | "Print"     >> beam.Map(print)
        )

if __name__ == "__main__":
    main()
