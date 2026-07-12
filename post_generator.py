
from few_shots import FewShotPosts
from llm_helper import llm

def get_length(length):
    if length=='short':
        return "1 to 10 lines"
    elif length=="medium":
        return "10 to 20 lines"
    else:
         return "more than 20 lines"

def generate_post(tag,language,length):
    length_string=get_length(length)
    fs = FewShotPosts()
    prompt=f'''
    Generate the Linkdin post using the below information. No Preamble.
    1. Topic = {tag}
    2. Language = {language}
    3. Length = {length_string}
    
    If language is Hinglish then it is mix of English and Hindi. 
    The Script of generated post should be in English.
    '''

    examples=fs.get_filtered_post(tag=tag,language=language,length=length)
    type(examples)
    if len(examples)>0:
        prompt+="4. Use the writing style as per the following examples"
        for i,post in enumerate(examples):
            post_text=post["text"]
            prompt+=f"\n\n Example {i+1},\n\n {post_text}"
            if i==1:
                break
    print(prompt)
    response=llm.invoke(prompt)
    return response.content

# if __name__=='__main__':
#     post=generate_post(tag='Webinar',language='Englsih',length=10)
#     print(post)