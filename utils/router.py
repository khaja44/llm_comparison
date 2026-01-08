from config import MODEL_CONFIG
def choose_models(task_type):
    if task_type == "coding":
        return ["chatgpt","gemini"]
    elif task_type == "fast response":
        return ["gemini"]
    elif task_type == "cost saving":
        return ["llama", "gemini"]
    else:
        return ["chatgpt", "llama", "gemini"]
    