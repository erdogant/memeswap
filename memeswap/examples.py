# %%
# import memeswap
# print(dir(memeswap))
# print(memeswap.__version__)

# %%
from memeswap import memeswap
model = memeswap()
example = model.import_example()
print(example)

out = model.swap(video=example['video'], image=example['image'])

# %%
