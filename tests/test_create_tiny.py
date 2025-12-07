def test_create_short_url(url_creator_endpoint):
    # site_url = 'https://babyimages.ru/kartinki/kot-kartinka-02.jpg'
    url_creator_endpoint.create_short_url_for_long_url(long_url = 'https://babyimages.ru/kartinki/kot-kartinka-02.jpg')

    #Asserts
    url_creator_endpoint.check_response_status_is_ok()
    url_creator_endpoint.check_long_url_same_as_sent()
    url_creator_endpoint.check_code_is_not_empty()


def test_custom_short_url(url_creator_endpoint, random_string):
    site_url = 'https://babyimages.ru/kartinka-02.jpg'
    code = random_string
    url_creator_endpoint.create_short_url_for_long_url(site_url, code)

    #Asserts
    url_creator_endpoint.check_response_status_is_ok()
    url_creator_endpoint.check_long_url_same_as_sent()
    url_creator_endpoint.check_long_url_same_as_sent()

