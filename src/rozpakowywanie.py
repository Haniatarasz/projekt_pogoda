import subprocess

for year in range(2001, 2024):
    for month in ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12']:
        command = ["powershell", "-Command", f'Expand-Archive -Path "../data/raw/{year}_{month}.zip" -Force -Destination "../data/unpacked"']

        subprocess.run(command, check=True)




#