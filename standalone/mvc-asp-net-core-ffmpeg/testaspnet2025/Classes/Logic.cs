using FFMpegCore;

namespace testaspnet2025.Classes
{
    public class Logic
    {
        public Logic(string webroot) {
            this.Webroot = webroot;
        }

        public string Webroot { get; set; }
        public static string CutsFolder = "\\cuts\\";

        public void ClipOneRandomFile(VideoFile file, TimeSpan timeFrom, TimeSpan timeTo) {
            var r = new Random();
            var cutName = r.Next(999999) + "cut" + Path.GetFileName(file.path);
            var cutPath = this.Webroot + CutsFolder + cutName;

            FFMpeg.SubVideo(file.path, cutPath, timeFrom, timeTo);
        }        

        public void ClipClips(List<VideoFile> files, int num)
        {
            for (int i = 0; i < num; i++)
            {
                var r = new Random();
                var rnd = r.Next(files.Count);
                var file = files[rnd];

                var times = this.getTime(file.path);

                this.ClipOneRandomFile(file, times.start, times.end);
            }
        }

        public Times getTime(string file)
        {
            var ffprobe = FFProbe.Analyse(file);
            TimeSpan duration = ffprobe.Duration;

            return this.getRandomTime(duration);
        }

        public Times getRandomTime(TimeSpan ts)
        {
            var r = new Random();

            var q = 1000000;

            int maxSeconds = 7;

            var seconds = r.Next(0, maxSeconds * q);
            var pointer = r.Next(0, (int)ts.TotalSeconds * q - seconds);

            var tsPointer = new TimeSpan(pointer);
            var tsAdd = new TimeSpan(seconds);
            var tsPointerEndCut = tsPointer.Add(tsAdd);

            return new Times { start = tsPointer, end = tsPointerEndCut};
        }

        public void mix()
        {
            string finallyPath = this.Webroot + "\\finally\\";
            string cutsPath = this.Webroot + "\\cuts\\";

            var videoFiles = Directory.GetFiles(cutsPath, "*.mp4");
            
            var r = new Random();
            var outputname = r.Next(999999) + "finally.mp4";
            var output = finallyPath + outputname;

            if (videoFiles.Length > 0)
            {
                FFMpeg.Join(output, videoFiles); 
                foreach (var videoFile in videoFiles)
                {
                    File.Delete(videoFile);
                }
            }
        }
    }
}
