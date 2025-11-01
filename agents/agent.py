import requests
import feedparser


class Agent:
    def __init__(self):
        pass

    def get_xml_content(self, url: str) -> str:
        print('getting rss feed', flush=True)
        try:
            res = requests.get(url)
            res.encoding = 'utf-8'
        except Exception as e:
            raise Exception('err while getting rss feed', e)

        return res.text

    def parse_xml_directly(self, content: str) -> feedparser.util.FeedParserDict:
        try:
            # file_path = f'feeds/{filename}.xml'
            d = feedparser.parse(content)
        except Exception as e:
            raise Exception('err while parsing xml file for feed', e)

        return d

    # gonna keep the file i/o versions just in case i need it
    def write_xml_file(self, filename: str, content: str) -> None:
        print('writing xml file for feed', flush=True)
        try:
            with open(f'feeds/{filename}.xml', 'w') as f:
                f.write(content)
        except Exception as e:
            raise Exception('err while writing xml file for feed', e)

    def parse_xml_file(self, filename: str) -> feedparser.util.FeedParserDict:
        try:
            file_path = f'feeds/{filename}.xml'
            d = feedparser.parse(file_path)
        except Exception as e:
            raise Exception('err while parsing xml file for feed', e)

        return d

    def parse_xml_directly(self, content: str) -> feedparser.util.FeedParserDict:
        try:
            # file_path = f'feeds/{filename}.xml'
            d = feedparser.parse(content)
        except Exception as e:
            raise Exception('err while parsing xml file for feed', e)

        return d