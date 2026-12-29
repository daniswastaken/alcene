# Create directory on Modal's storage server

import os
import modal

app = modal.App("setup-ousia")
vol = modal.volume.from_name("ousia", create_if_missing=True)


@app.function(volumes={"/data": vol})
def init_dirs():
    for path in [
        # All the path you want
        "data/datasets/pretraining",
        "data/datasets/sft",
        "data/tokenizers",
        "data/checkpoints",
    ]:
        # Create the path, if it already exist
        # then it's fine
        os.makedirs(path, exist_ok=True)
    # Make the changes to the server disk
    vol.commit()

@app.local_entrypoint()
def main():
    init_dirs.remote()
