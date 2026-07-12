import json
import pandas as pd
from langchain_core import language_models


class FewShotPosts:
    def __init__(self,file_path="data/processd_posts.json"):
        self.df=None
        self.unique_tag=None
        self.load_post(file_path)
        # print(self.unique_tag)

    def load_post(self,file_path):
        with open(file_path,encoding='utf-8') as f:
            posts=json.load(f)
            self.df=pd.json_normalize(posts)
            self.df['length']=self.df['line_count'].apply(self.categorize_length)
            all_tags=self.df['tags'].apply(lambda x:x).sum()
            self.unique_tag=set(list(all_tags))




    def categorize_length(self,line_count):
        if line_count<10:
            return "short"
        elif 10<=line_count<=20:
            return "medium"
        else:
            return "long"

    def get_tags(self):
        return self.unique_tag

    def get_filtered_post(self,tag, length, language):
        filtered_post=self.df[
            (self.df['language']==language) &
            (self.df['length']==length)&
            (self.df['tags'].apply(lambda tags: tag in tags))
        ]
        return filtered_post.to_dict(orient='records')

# if __name__=="__main__":
#     fs=FewShotPosts()
#     fs.get_filtered_post(tag="Webinar",length="long",language="English" )