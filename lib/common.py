


async def join_file_path(data):
    path = getattr(data, "show_file_path")
    name = getattr(data, "show_file_name")

    return path+name
