from github import Github

github = Github()


def get_repo_info(repo_name: str) -> dict[str, str]:
    repo = github.get_repo(repo_name)

    return {"Name": repo.name,
            "FullName": repo.full_name,
            "Description": repo.description,
            "Default_branch": repo.default_branch}


def get_file_content_from_repo(repo_name: str, file_name: str, branch_name: str):
    repo = github.get_repo(repo_name)
    file_content = repo.get_contents(file_name, ref=branch_name)
    return file_content.decoded_content.decode("utf-8")
