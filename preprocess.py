import json
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

from llm_helper import llm


def extract_metadata(post):
    template='''
    You are given a Linkdin Post. You need to extract number of lines, language of post and tags.
    1. Return a valis JSON. No Preamble.
    2. JSON Object should have exactly three keys: line_count,language and tags.
    3. tags is an array of tags. extract maximum two tags.
    4. Language should English or Hinglish ( hinglish meaning hindi + english).
    
    Here is the actual post on which you need to perform the task.
    {post}
    '''
    pt=PromptTemplate.from_template(template)
    chain=pt|llm
    response=chain.invoke(input={'post':post})
    try:
        json_parser=JsonOutputParser()
        res=json_parser.parse(response.content)
    except OutputParserException:
        raise OutputParserException("Contetx too big. unable to aprse jobs.")

    return res


def process_posts(raw_file_pst,processed_file_path="data/processd_posts.json"):
    with open(raw_file_pst,encoding='utf-8') as file:
        posts=json.load(file)
        enriched_posts=[]
        for post in posts:
            metadata=extract_metadata(post)
            enriched_post=post|metadata
            enriched_posts.append(enriched_post)
    unified_tags=get_unified_tags(enriched_posts)
    for post in enriched_posts:
        current_tags=post['tags']
        new_tags={unified_tags[tag] for tag in current_tags}
        post["tags"]=list(new_tags)

    with open(processed_file_path,'w',encoding='utf-8') as file:
        json.dump(enriched_posts,file,indent=4)


def get_unified_tags(post_with_metadata):
    unique_tags=set()
    for post in post_with_metadata:
        unique_tags.update(post['tags'])
    unique_tags_list=','.join(unique_tags)

    template='''I will give a list of tags. You need to unify tags with the following requirements.
    1. Tags are unified and merged to create a shorter list.
        Example 1: "Jobseeker","Job Hunting" can be all merged together into single tag "Job Search.
        Example 2: "Motivation","Inspiration", "Drive" can be mapped to "Motivation".
        Example 3: "Personal Growth", "Personal Development", "self Improvement" can be mapped to "Self Improvement",
        Example 4: "Scam Alert", "Job Scam" etc. can be mappped to "Scam".
        
    2. Each tag should be follow title case convention. Example: "Motivation","Job Search".
    3. Output should be JSON object. No Preamble.
    4. Output should have mapping of original tags and unified tags.
       For Example: {{"Job Search":"Job Search","Job Search":"Job Hunting","Motivation":"Motivation"}}
        
    here is the list of tags:
    '''+f'{unique_tags_list}'


    pt=PromptTemplate.from_template(template)
    chain=pt|llm
    response = chain.invoke(input={"tags": str(unique_tags_list)})
    try:
        json_parser=JsonOutputParser()
        res=json_parser.parse(response.content)
    except OutputParserException:
        raise OutputParserException("Contetx too big. unable to aprse jobs.")

    return res
if __name__ == '__main__':
    process_posts("data/raw_posts.json","data/processd_posts.json")