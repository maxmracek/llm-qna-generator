## Usage

To run, just call the syntheticdatageneration.py file with python. e.g.

`python syntheticdatageneration.py`

It will be run on all the files within the docs folder, which already has some provided for you. The question and answer pairs are output into a file named `trainingqna.jsonl`. 

Even if the number of questions per prompt is low, the program still might take a while to run.

## Options

In the config.yaml file, you can change the number of questions generated per prompt (per file) and the number of prompts. 

The prompts are listed in an array in the prompt_template.py file and can be changed by opening the file in a text editor. If there are fewer prompts in this array than set in the config, the program will have errors. 

## References

Based on https://github.com/nicknochnack/EndToEndLoRA

pdf sources:  
https://arxiv.org/abs/2508.01261  
https://arxiv.org/abs/2508.01598  
https://arxiv.org/abs/2508.01819