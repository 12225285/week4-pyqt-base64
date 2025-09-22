from base64_tool import file_to_base64, base64_to_file

b = file_to_base64("test.png")       # test.png 换成项目里真实的小图片
base64_to_file(b, "restored.png")
print("ok")