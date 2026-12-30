1. `display_id: int = Field(default=None, sa_column_kwargs={"autoincrement": True}, index=True, unique=True)`
    * `None` is being sent for the display id due to the Sqlite behaviour regarding non PK coluns 
    * it is set as not null but it is not the PK (UUID is ), therefore SQLite doesnt autommatically fill in the next nuber unless configured to or provide the number itself.
    * therefore using the SQLalchemy sa_column to be explicit 
    * or manually calculate it in the `create_user` function
    """
    result = await db.execute(select(func.max(User.display_id)))
    max_id = result.scalar() or 0
    """
    `Then in the new user object`
    """
    display_id=max_id + 1
    """"


2. 
+ `uv run fastapi dev main.py --log-level debug 2>&1 | Tee-Object -FileP `...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (Usage: fastapi dev [OPTIONS] [PATH]:String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError
 
Try 'fastapi dev -h' for help.
+- Error ---------------------------------------------------------------------+
| No such option: --log-level                                                 |
+-----------------------------------------------------------------------------+

uv run fastapi is failing while resolving the FastAPI script.`fastaspi dev` autoreloads when files change, and because `server.log` is inside the project, writing to it triggers repeated reloads. Bypass that script launcher by running the CLI as a Python module in PowerShell:

```text
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
uv run python -m fastapi_cli dev main.py --no-reload 2>&1 | Tee-Object -FilePath server.log -Append

```