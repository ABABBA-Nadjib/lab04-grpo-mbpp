import os
import re

import streamlit as st
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = os.getenv("MODEL_ID", "MedNadjib/qwen2.5-coder-0.5b-mbpp-grpo")


@st.cache_resource(show_spinner="Loading the model...")
def load(model_id):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    tok = AutoTokenizer.from_pretrained(model_id)
    if tok.pad_token_id is None and tok.eos_token_id is not None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(model_id, dtype=dtype).to(device).eval()
    return tok, model


def extract_code(text):
    m = re.search(r"```(?:python)?\s*\n(.*?)```", text, re.DOTALL)
    return (m.group(1) if m else text).strip()


st.set_page_config(page_title="Python function writer", page_icon="🐍")
st.title("Python function writer")
st.caption(f"GRPO-trained model running locally: {MODEL_ID}")
if MODEL_ID.startswith("__"):
    st.error("No model is set. Set the MODEL_ID environment variable to your Hugging Face model.")
    st.stop()

task = st.text_area("Describe the function", "Write a function that returns the largest number in a list.")
test = st.text_input("Example test (optional)", "assert largest([3, 9, 2]) == 9")

if st.button("Generate code", type="primary"):
    st.session_state.pop("code", None)
    if not task.strip():
        st.warning("Describe the function first.")
    else:
        try:
            tok, model = load(MODEL_ID)
            text = task + "\n"
            if test.strip():
                text += f"Your function must pass this test:\n{test}\n"
            text += "Reply with only one Python code block."
            enc = tok.apply_chat_template(
                [{"role": "user", "content": text}],
                add_generation_prompt=True,
                return_tensors="pt",
                return_dict=True,
            ).to(model.device)
            pad_id = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id
            with st.spinner("Generating..."), torch.no_grad():
                out = model.generate(**enc, max_new_tokens=256, do_sample=False, pad_token_id=pad_id)
            st.session_state.code = extract_code(
                tok.decode(out[0, enc["input_ids"].shape[1]:], skip_special_tokens=True)
            )
        except OSError as e:
            st.error(f"Could not load the model. Check MODEL_ID and the connection (first run only). {e}")
        except Exception as e:
            st.error(f"Generation failed: {e}")

if "code" in st.session_state:
    if st.session_state.code:
        st.code(st.session_state.code, language="python")   # has a copy button
        st.download_button("Download .py", st.session_state.code, "function.py")
        st.caption("Review the code before running it.")
    else:
        st.warning("The model returned nothing. Try a clearer description.")
