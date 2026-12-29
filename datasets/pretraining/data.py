# This script used to pull training data and prepare it 
# to be used in pretraining stage. Using the Modal
# server as the training and storage platform.

# To be imported:
# [ ] climbix-400b-shuffle
# [ ] cosmopedia-v2
# [ ] Nemotron-CC-Math-v1 (discarding LaTeX is required)
# [ ] Nemotron-CC-Code-v1 (only pickup short Python)
# [ ] tinystories-gpt4-clean

# Synthetic inline (TBD) [Arithmetic + short Python]

import modal
