# Copyright 2026 KOBROS-TECH LTD <https://www.kobros-tech.com>
# License: AGPL-3.0 or later (http://www.gnu.org/licenses/agpl)

{
    "name": "Authentication OAuth2 Code Flow",
    "version": "20.0.1.0.0",
    "license": "AGPL-3",
    "author": "KOBROS-TECH LTD",
    "maintainers": ["kobros-tech"],
    "website": "https://github.com/kobros-tech/auth_oauth_code_flow/tree/20.0",
    "summary": """
    OAuth2 Authorization Code flow for providers without OpenID Connect
    (e.g. GitHub)
    """,
    "depends": ["auth_oauth"],
    "data": [
        "views/auth_oauth_provider.xml",
        "data/auth_oauth_data.xml",
    ],
    "images": [
        "static/description/banner.png",
    ],
    "assets": {
        "web.assets_frontend": [
            "auth_oauth_code_flow/static/src/scss/auth_oauth_code_flow.scss",
        ],
    },
}
