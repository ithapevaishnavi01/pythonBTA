import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

sns.get_dataset_names()

penguins = sns.load_dataset('penguins')
# print(penguins.head())
# print(penguins["species"].value_counts())

#palate --used to change the color of the plot

# sns.scatterplot(data=penguins, x="bill_length_mm", y="bill_depth_mm", hue="species" , style="species", size="body_mass_g", sizes=(20, 200), palette="pastel")
# sns.set_style("whitegrid")
# sns.set_context("notebook")
# sns.despine()
# plt.show()


# sns.scatterplot(data=penguins, x="species", y="body_mass_g", hue="island" , alpha=0.7)
# plt.show()
#----its overlapping so we can use stripplot to avoid overlapping


# sns.stripplot(data=penguins, x="species", y="body_mass_g", hue="island" , alpha=0.7 , dodge=True, jitter=True)
# plt.show()

#swarmplot --used to show the distribution of data points along with the scatter plot
# sns.swarmplot(data=penguins, x="species", y="body_mass_g", hue="island" , alpha=0.7 )
# plt.show()


#histogram
# sns.histplot(data = penguins , x = "body_mass_g" , hue = "sex")
# plt.show()

#regression plot
# sns.regplot(data=penguins, x="body_mass_g" , y = "flipper_length_mm" )
# plt.show()

#line plot
# sns.set_style("whitegrid")
# sns.lineplot(data = penguins , x = "body_mass_g" , y="flipper_length_mm")
# plt.show()

#joint plot
# sns.jointplot(data = penguins , x = "body_mass_g" , y="flipper_length_mm" , hue="sex",kind="scatter") 
# plt.show()

#bar plot
# sns.barplot(data = penguins , x = "species" , y="flipper_length_mm" ,hue="sex",estimator= np.std)
# plt.show()

#countplot
# sns.countplot(data = penguins , x = "species" )
# plt.show()

#boxplot
# sns.boxplot(data=penguins ,x = "species" , y="flipper_length_mm" ,hue="sex")
# plt.show()

#violin plot
# sns.violinplot(data=penguins , x = "species" , y="flipper_length_mm" ,hue="sex" , split=True)
# plt.show()

#violin and swarm plot
# sns.violinplot(data=penguins , x = "species" , y="flipper_length_mm"  )
# sns.swarmplot(data=penguins , x = "species" , y="flipper_length_mm" ,color="black" , size=3 )
# plt.show()

#kde plot
# sns.kdeplot(data=penguins , x = "body_mass_g" , fill=True , hue="species")
# plt.show()

#heatmap
# columns = ["bill_length_mm" , "bill_depth_mm" , "body_mass_g" , "flipper_length_mm"]
# sns.heatmap(data = penguins[columns].corr() , annot=True , vmin=-0.2)
# plt.show()

#rug plot
# sns.rugplot(data=penguins ,y="flipper_length_mm",height=2,hue="body_mass_g")
# plt.show()

#pair plot---
#in this digonal line known as kde
# columns = ["bill_length_mm" , "bill_depth_mm" , "body_mass_g" , "flipper_length_mm"]
# sns.pairplot(data=penguins[columns])
# plt.show()

#pair grid----> subplot grid for ploting pair wise relationship in a dataset
graph = sns.PairGrid(data=penguins , hue = "sex" , palette="Set2")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.show()



