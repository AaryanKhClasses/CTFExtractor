# CTFExtractor
A script to extract challenges and attachments from a CTFd-based CTF platform.

## How to Use?
### Dependencies:
1. A Python environment (3.x) is required to execute the python file. You can download it from [here](https://www.python.org/downloads/).
2. Install the required Python packages using pip:
```bash
pip install selenium requests
```

> [!NOTE]
> It is advised to use a virtual environment to avoid dependency conflicts. You can create one using:
> ```bash
> python -m venv .venv
> .venv\Scripts\activate  # On Windows
> source .venv/bin/activate  # On Unix or MacOS
> ```

### Configuration:
1. In **script.py**, modify the configuration section to set your CTF URL, CTF name, username, and password:
```python
CTF_URL = ""
CTF_NAME = ""
USERNAME = ""
PASSWORD = ""
```
2. In **template.md**, customize the markdown template as per your requirements. This markdown file will be used to generate all the `README.md` files for each challenge.

> [!NOTE]
> The following placeholders can be used in the template:
> - `{name}`: Challenge name
> - `{ctf_name}`: CTF name
> - `{desc}`: Challenge description
> - `{value}`: Challenge value (points)

### Running the Script:
After downloading the dependencies and configuring the script, run the script using:
```bash
python script.py
```
This will create a directory named after the CTF, containing subdirectories for each challenge with their respective `README.md` files and attachments.

## Contributing:
Feel free to fork the repository and submit pull requests for any improvements or bug fixes. Also, report any issues you encounter.

## License:
This project is licensed under the GNU General Public License v3.0. See the [LICENSE](./LICENSE) file for details. The project is owned by [AaryanKh](https://github.com/AaryanKhClasses).
