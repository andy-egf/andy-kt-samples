# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "apache-beam",
# ]
# ///

import apache_beam as beam

def main():
    with beam.Pipeline() as p:
        (
            p
            | "Create"  >> beam.Create([1, 2, 5])
            | "Square"  >> beam.Map(lambda x: x ** 2)
            | "Sum"     >> beam.CombineGlobally(sum)
            | "Print"   >> beam.Map(lambda total: print(f"Result: {total}"))
        )

if __name__ == "__main__":
    main()
