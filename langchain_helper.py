import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda,RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
from secretkey import API_KEY

#Google api key
os.environ['GOOGlE_API_KEY'] = API_KEY

#define model
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite',temperature = 0.6,api_key=API_KEY)



def generate_restaurant_name_and_items(cuisine):
    #----Chain 1 ------
    #templates for chain 1
    prompt_template_name = PromptTemplate.from_template(
        "I want to open a restaurant for {cuisine} food. Suggest me only one fancy name for this.Give me only one name.Do not give any extra sentence or word,just name."
    )

    #Chain 1 (Restaurant Name)
    name_chain = prompt_template_name | llm | StrOutputParser()


    #----Chain 2 -----
    #templates for chain 2
    prompt_template_menu_items = PromptTemplate.from_template(
        "Suggest some menu items for {restaurant_name}.Return it as a comma separated list.Give me only one list of menu items containing 10 to 15 itmes.Do not give any extra sentence or word,just list"
    )

    #Chain 2 ( Menu Items )
    menu_items_chain = prompt_template_menu_items | llm


    #---- Sequential Chain ----
    #Connect all chains to sequential chain
    sequential_chain =(
        name_chain
        | RunnableLambda(lambda name:{"restaurant_name":str(name)} )
        | {
            "restaurant_name": RunnablePassthrough(),
            "menu_items":menu_items_chain
        }
    )

    #Generate Response & Return response 
    response = sequential_chain.invoke({"cuisine":cuisine})

    restaurant_name = response['restaurant_name']
    menu_items = response['menu_items'].content
    
    return {
        "restaurant_name":restaurant_name,
        "menu_items":menu_items
    }




if __name__ == "__main__":
    res = generate_restaurant_name_and_items("Indian")
    print(res['restaurant_name'])
    print(res['menu_items'])