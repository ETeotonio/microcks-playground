# microcks-playground

## Description

This repository has what I used to experiment and test [Microcks](https://microcks.io/), a new incubating project by CNCF, developed by Laurent Broudoux. More in these links:

https://www.cncf.io/blog/2026/05/07/microcks-becomes-a-cncf-incubating-project/

https://github.com/microcks

This was based on the tutorial in [Microcks Tutorial](https://microcks.io/documentation/tutorials/)

## Starting

To run Microcks you will need to have:

- Podman or Docker installed

Then run:

docker run -p 8585:8080 -it --rm quay.io/microcks/microcks-uber:latest-native 

Once installed, open your browser in [Localhost](http://localhost:8585)

From here you can import your api, create jobs or use pre-defined APIs from [Microcks Hub](https://hub.microcks.io/).

## API And Services

### REST API

In here you can manually define or import your API Definition using the upload button. For these tests I'm going to use both.

#### Import API Model

For this, it's required a yaml file like [REST_FinancialProducts_API.yaml](/REST_APIs/REST_FinancialProducts_API.yaml), which contains an example of an API for financial products.

#### Testing the API

Once that is loaded into Services and API, you can see the endpoints, the conformance index, the documentation for it, see the logs for the API invocations.

For this test specifically, I created the app in Python [test_financial_products.py](/TEST_APPS/test_financial_products.py), where you can see Microcks API being called.

To run the tests, use:


##### Create the products using the CSV

```
python test_financial_products.py --api-url http://localhost:8585 --create-from-csv products_data.csv
```

##### List all the products

```
python test_financial_products.py --api-url http://localhost:8585 --list-products
```

##### Both Operations

```
python test_financial_products.py --api-url http://localhost:8585 --create-from-csv products_data.csv --list-products
```

Back to Microcks, in the API Description, you can see the mock URL, the response type and even get the live traces of it, this is specially useful when testing.


### Authenticated REST API

Microcks also supports authentication, that was tested loading the file [REST_FinancialProducts_API_Auth.yaml](/REST_APIs/REST_FinancialProducts_API_Auth.yaml) to Microcks and testing directly via cURL:

```bash
curl -i -X POST \
  'http://localhost:8585/rest/Financial+Products+API+(Authenticated+POST)/1.0.0/financial-products' \
  -H 'Authorization: Bearer YOUR_TOKEN_HERE' \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Apple Inc.",
    "ticker": "AAPL",
    "productType": "stock",
    "currency": "USD",
    "riskProfile": "medium",
    "issuer": "Apple",
    "minInvestment": 100,
    "description": "Leading technology company specializing in consumer electronics"
  }'
```

With that it will generate an output like:

```
HTTP/1.1 201 
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: POST, PUT, GET, OPTIONS, DELETE
Access-Control-Max-Age: 3600
Access-Control-Allow-Headers: authorization, content-length, host, content-type, user-agent, accept
X-Content-Type-Options: nosniff
X-XSS-Protection: 0
Cache-Control: no-cache, no-store, max-age=0, must-revalidate
Pragma: no-cache
Expires: 0
Content-Type: application/json;charset=UTF-8
Content-Length: 348
Date: Sat, 09 May 2026 07:53:29 GMT

{"id":"550e8400-e29b-41d4-a716-446655440000","name":"Apple Inc.","ticker":"AAPL","productType":"stock","currency":"USD","riskProfile":"medium","issuer":"Apple","minInvestment":100,"description":"Leading technology company specializing in consumer electronics","createdAt":"2026-05-08T15:00:00Z","updatedAt":"2026-05-08T15:00:00Z","status":"active"}%   
```

This is interesting, mainly for a highly controlled environment, where authentication is mandatory and to replicate the behaviour of real APIs.
