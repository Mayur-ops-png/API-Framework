def get_auth_headers(token):
    return {"Authorization": "Bearer {}".format(token)}
