ErrorCode = {404: "Not Found",500: "Internal Server Error",405: "Method Not Allowed",408: "Request Timeout",503: "Service Unavailable"}

while True:
    Error_code = int(input("Enter error code: "))
    if Error_code not in ErrorCode:
        print("Error Code Cannot Be Found")
    else:
        print(ErrorCode[Error_code])

