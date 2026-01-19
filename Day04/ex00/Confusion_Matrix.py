import matplotlib.pyplot as plt

import pandas as pd
import sys

def count_labels(file1, file2):
    jedi_prediction = 0
    sith_prediction = 0
    jedi = 0
    sith = 0
    jedi_vp = 0
    sith_vp = 0
    
    try:
        with open(file1, 'r') as f1, open(file2, 'r') as f2:
            lignes_prediction = f1.readlines() 
            lignes = f2.readlines()
            for i in range(len(lignes)):
                pred_label = lignes_prediction[i].strip().lower()
                true_label = lignes[i].strip().lower()

                if pred_label == 'jedi':
                    jedi_prediction += 1
                    if true_label == 'jedi':
                        jedi_vp += 1
                elif pred_label == 'sith':
                    sith_prediction += 1
                    if true_label == 'sith':
                        sith_vp += 1

                if true_label == 'jedi':
                    jedi += 1
                elif true_label == 'sith':
                    sith += 1

        return {
            'jedi_prediction': jedi_prediction,
            'sith_prediction': sith_prediction,
            'jedi': jedi,
            'sith': sith,
            'jedi_vp': jedi_vp,
            'sith_vp': sith_vp
        }

    except FileNotFoundError as e:
        print(f"Error: File not found - {e}")    

# param = sys.argv[1:3]

labels = count_labels(sys.argv[1], sys.argv[2])
print(labels)
df = pd.DataFrame()

df.index = ['jedi', 'sith']
df["precision"] = [labels['jedi_vp'] / labels['jedi_prediction'],
                    labels['sith_vp'] / labels['sith_prediction']]
df["recall"] = [labels['jedi_vp'] / labels['jedi'],
                labels['sith_vp'] / labels['sith']]
df['f1-score'] = (2 * df['precision'] * df['recall'] / (df['precision'] + df['recall']))
df["total"] = [labels['jedi'], labels['sith']]

df = df.round(2)
print(df)

confusion_matrix = pd.DataFrame()
confusion_matrix['Predicted Jedi'] = [labels['jedi_vp'], labels['sith'] - labels['sith_vp']]
confusion_matrix['Predicted Sith'] = [labels['jedi'] - labels['jedi_vp'], labels['sith_vp']]
confusion_matrix.index = ['True Jedi', 'True Sith']


print(confusion_matrix)

plt.imshow(confusion_matrix.values)
plt.colorbar()

for i in range(len(confusion_matrix)):
    for j in range(len(confusion_matrix.columns)):
        plt.text(j, i, confusion_matrix.values[i, j], 
                ha='center', va='center', fontsize=16)

plt.xticks(range(len(confusion_matrix.columns)), confusion_matrix.columns)
plt.yticks(range(len(confusion_matrix)), confusion_matrix.index)
plt.show()