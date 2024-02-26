import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


rng = np.random.default_rng()

betas = rng.normal(0, 1, 100)


# plot 100 barplots with heights observed from random normal
# distribution with mean 0 and standard deviation 1


sns.barplot(x = np.arange(100), y = betas)
plt.savefig("../figures/betaEffects.png", dpi = 300)
