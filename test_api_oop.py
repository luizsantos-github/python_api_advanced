from api_client_model import ApiClient

baseUrl = 'https://api.github.com'
client = ApiClient(baseUrl)
print(client.get('/users/octocat'))