# LAB 04: Python code generation with GRPO (MBPP)

**Team:** ABABBA Mohammed Nadjib, Megdoud Ayoub

## Description
Given a task description, the model writes a Python function.
Base model: Qwen/Qwen2.5-Coder-0.5B-Instruct. Method: GRPO + LoRA. Reward: fraction of unit tests passed.

Trained model: https://huggingface.co/MedNadjib/qwen2.5-coder-0.5b-mbpp-grpo

## Data
MBPP (full): train 374, validation 90, test 500.
The first test of each task is shown in the prompt and is also part of the score.

## Experiments (validation, one change at a time)
| run | mean_reward | pass@1 | changed | compared_to | lr | temperature | lora_r | steps | seed | minutes |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline (no training) | 0.4111111111111111 | 0.37777777777777777 | - | - | - | - | - | - | - | - |
| A_reference | 0.4074074074074074 | 0.36666666666666664 | - | - | 1e-05 | 0.8 | 16.0 | 60.0 | 42.0 | 15.0 |
| B_lr | 0.43333333333333335 | 0.37777777777777777 | lr | A_reference | 5e-05 | 0.8 | 16.0 | 60.0 | 42.0 | 15.9 |
| C_temperature | 0.3888888888888889 | 0.3333333333333333 | temperature | B_lr | 5e-05 | 1.0 | 16.0 | 60.0 | 42.0 | 14.4 |
| D_lora_r | 0.39629629629629626 | 0.36666666666666664 | lora_r | B_lr | 5e-05 | 0.8 | 32.0 | 60.0 | 42.0 | 18.4 |
| final | 0.4296296296296296 | 0.36666666666666664 | steps | B_lr | 5e-05 | 0.8 | 16.0 | 300.0 | 42.0 | 55.0 |

Best configuration (highest validation mean reward): {'lr': 5e-05, 'temperature': 0.8, 'lora_r': 16}. Final training: 300 steps.

![Experiment reward curves](reward_curves_experiments.png)

![Final reward curve](reward_curve.png)

## Test results (evaluated once)
| Test metric | Before | After |
|---|---|---|
| mean_reward | 0.388 | 0.433 |
| pass@1 | 0.310 | 0.352 |

## Five examples
### Success: Write a function to sort a given matrix in ascending order according to the sum of its rows.
Reward before: 1.00 | after: 1.00

~~~python
def sort_matrix(matrix):
    return sorted(matrix, key=sum)
~~~

### Success: Write a python function to find the volume of a triangular prism.
Reward before: 0.00 | after: 1.00

~~~python
def find_Volume(length, width, height):
    return (length * width * height) / 2
~~~

### Success: Write a function to find the perimeter of a square.
Reward before: 1.00 | after: 1.00

~~~python
def square_perimeter(side_length):
  return 4 * side_length
~~~

### Failure: Write a python function to remove first and last occurrence of a given character from the string.
Reward before: 1.00 | after: 0.67

~~~python
def remove_Occ(s, c):
    return s[1:-1]
~~~

### Failure: Write a function to count the most common words in a dictionary.
Reward before: 0.00 | after: 0.00

~~~python
def count_common(dict1):
    from collections import Counter
    # Count the frequency of each word
    word_count = Counter(dict1)
    # Find the maximum frequency
    max_freq = max(word_count.values())
    # Filter words that have the maximum frequency
    common_words = {word: freq for word, freq in word_count.items() if freq == max_freq}
    return common_words
~~~


## Demo video
<!-- VIDEO_URL_START -->https://drive.google.com/file/d/1P0vds2l_npMEGyT3_7R3cLG2lbqbqXoy/view?usp=drive_link<!-- VIDEO_URL_END -->

## How to run
~~~bash
pip install -r requirements.txt
streamlit run app.py
~~~
The model is downloaded once from Hugging Face and runs locally (CPU or GPU). No paid API is used.

## Files
- LAB04_GRPO_MBPP.ipynb: data, training, experiments, evaluation (run in Colab with a T4 GPU)
- app.py, requirements.txt: web app (inference environment)
- requirements-train.txt: training environment packages
- experiments.csv, test_results.json, examples.md, reward curves: results

## Limitations
Small model (0.5B). Generated code is executed without a secure sandbox during training and evaluation.
