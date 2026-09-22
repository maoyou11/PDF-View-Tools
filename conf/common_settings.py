



SELECT_KEY =  ("name", "uk_user_id", "uk_mobile_phone_number")


# 允许所有来源，生产环境不要用*，改成前端域名
CORS_ORIGINS = ["*"]
# 允许携带 Cookie、Token 凭证
CORS_CREDENTIALS = True
# 允许所有请求方法 GET/POST/PUT/DELETE等
CORS_METHODS = ["*"]
# 允许所有请求头
CORS_HEADERS = ["*"]