import time

from  selene import by, be
from  selene import browser
from  selene import query
from  selene.support.shared.jquery_style import s, ss

def test_hub():
    browser.open('https://github.com')

    s('.js-header-menu-toggle').click()

    s('//*[@data-target="qbsearch-input.inputButtonText"]').click()
    s('#query-builder-test').send_keys('eroshenkoam/allure-testops-utils')
    s('#query-builder-test').submit()
    s(by.link_text('eroshenkoam/allure-testops-utils')).click()

    s('#issues-tab').click()
    time.sleep(1)
    elements = ss('//div[contains(@class ,"DescriptionItem-module")]')
    #element.click()
    print(f'len elements = {len(elements)}')


    '''
    print(elements[1].get(query.inner_html))
    elements = ss('//div[contains(@class ,"DescriptionItem-module")]')
    print(f'len elements = {len(elements)}')
    '''
    for e in elements:
        print(e.get(query.text))
        if e.get(query.text).__contains__('#48') :
            print("ok")
            break



    time.sleep(6)


    '''
    
    s(by.text('#48')).should(be.visible)   

    
    
    
    '''

