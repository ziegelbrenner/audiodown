for %%f in (*.webm) do (
  echo Verarbeite: %%f
  ffmpeg -y -i "%%f" -vn -c:a libmp3lame -q:a 2 "%%~nf.mp3"
)
