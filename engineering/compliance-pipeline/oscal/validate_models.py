"""Check the component definition and profile against the two pinned NIST schemas."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from assess_iam import validate_schema

ROOT = Path(__file__).resolve().parent
RELEASE = "https://github.com/usnistgov/OSCAL/releases/download/v1.2.2"
MODELS = {
    "component": ("component-definitions/my-pipeline/component-definition.json",
                  "3b6e0765c44037c4d1bfb2cdb972713917d3eca73e566c0e6c6881a565638830"),
    "profile": ("profiles/grc-pipeline-profile/profile.json",
                "04329bd68032f48825f712f79576b3fd00e129e59d3597beb56ed72c17277f66"),
}


def validate_models(schemas=None):
    with TemporaryDirectory() as tmp:
        for model, (document, digest) in MODELS.items():
            name = f"oscal_{model}_schema.json"
            schema = (schemas or Path(tmp)) / name
            if schemas is None:
                with urlopen(f"{RELEASE}/{name}", timeout=30) as response:  # noqa: S310 - fixed https address
                    schema.write_bytes(response.read())
            if sha256(schema.read_bytes()).hexdigest() != digest:
                raise ValueError(f"{name} checksum mismatch")
            validate_schema(json.loads((ROOT / document).read_bytes()), schema)
            print(f"VALID {document} (OSCAL 1.2.2)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schemas", type=Path, help="Use a local directory of NIST schemas offline")
    validate_models(parser.parse_args().schemas)
