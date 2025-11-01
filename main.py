import feedparser
import requests
from typing import List
from agents.wired_agent import Wired_agent
from agents.POB_agent import POB_agent

def wired_workflow() -> List[dict]:
    wired_agent = Wired_agent()
    wired_xml_content = wired_agent.get_xml_content('https://www.wired.com/feed/rss')
    wired_dict_obj = wired_agent.parse_xml_directly(wired_xml_content)
    article_list = wired_agent.extract_metadata(wired_dict_obj)

    print(wired_agent.print_filtered_articles(article_list))

    return article_list

def pob_workflow() -> List[dict]:
    pob_agent = POB_agent()
    pob_xml_content = pob_agent.get_xml_content('https://philosophyofbrains.com/feed')
    pob_dict_obj = pob_agent.parse_xml_directly(pob_xml_content)
    article_list = pob_agent.extract_metadata(pob_dict_obj)

    print(pob_agent.print_filtered_articles(article_list))

    return article_list

# wired_articles = wired_workflow()
# pob_artciles = pob_workflow()

