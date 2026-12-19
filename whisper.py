import mlx_whisper

# The first time this runs, it will download the model to your Mac.
# You can specify larger, more accurate models by changing the path_or_hf_repo argument.
result = mlx_whisper.transcribe("test.wav")

print(result["text"])