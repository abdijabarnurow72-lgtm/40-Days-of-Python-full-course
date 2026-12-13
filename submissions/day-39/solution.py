import matplotlib.pyplot as plt

def analyze_subjects(df):
    return {"average":float(df["average_mark"].mean()),"highest_subject":df.loc[df["average_mark"].idxmax(),"subject"],"count":len(df)}
def save_chart(df,path):
    fig,ax=plt.subplots(figsize=(8,5)); ax.bar(df["subject"],df["average_mark"]); ax.set_title("Average Mark by Subject"); ax.set_xlabel("Subject"); ax.set_ylabel("Average mark"); fig.tight_layout(); fig.savefig(path); plt.close(fig)
