using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Hosting.Internal;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text.Json;
using testaspnet2025.Classes;
using testaspnet2025.Models;

namespace testaspnet2025.Controllers
{
    public class HomeController : Controller
    {
        private readonly ILogger<HomeController> _logger;

        private readonly IWebHostEnvironment _hostingEnvironment;

        public HomeController(ILogger<HomeController> logger, IWebHostEnvironment hostingEnvironment)
        {
            _logger = logger;
            _hostingEnvironment = hostingEnvironment;
        }
        
        public IActionResult Index()
        {
            string webRootPath = _hostingEnvironment.WebRootPath;
            string videosPath = webRootPath + "\\videos\\";
            string videosCutsPath = webRootPath + "\\cuts\\";
            string finallyPath = webRootPath + "\\finally\\";

            var videoFiles = Directory.GetFiles(videosPath, "*.mp4");
            var files = new List<VideoFile>();

            foreach (var file in videoFiles)
            {
                var fileEntry = new VideoFile { name = Path.GetFileName(file), src = "/videos/" + Path.GetFileName(file), path = file };
                files.Add(fileEntry);
            }

            ViewBag.files = files;

            var videoCutsFiles = Directory.GetFiles(videosCutsPath, "*.mp4");
            var cutsFiles = new List<VideoFile>();

            foreach (var file in videoCutsFiles)
            {
                var fileEntry = new VideoFile { name = Path.GetFileName(file), src = "/cuts/" + Path.GetFileName(file), path = file };
                cutsFiles.Add(fileEntry);
            }

            ViewBag.cutsFiles = cutsFiles;

            var finallyFiles = Directory.GetFiles(finallyPath, "*.mp4");
            var finallyVideoFiles = new List<VideoFile>();

            foreach (var file in finallyFiles)
            {
                var fileEntry = new VideoFile { name = Path.GetFileName(file), src = "/finally/" + Path.GetFileName(file), path = file };
                finallyVideoFiles.Add(fileEntry);
            }

            ViewBag.finallyFiles = finallyVideoFiles;

            return View();
        }

        public IActionResult Make()
        {
            string webRootPath = _hostingEnvironment.WebRootPath;
            string videosPath = webRootPath + "\\videos\\";

            var videoFiles = Directory.GetFiles(videosPath, "*.mp4");
            var files = new List<VideoFile>();

            foreach (var file in videoFiles)
            {
                var fileEntry = new VideoFile { name = Path.GetFileName(file), src = "/videos/" + Path.GetFileName(file), path = file };
                files.Add(fileEntry);
            }

            var l = new Logic(webRootPath);
            l.ClipClips(files, 10);

            return new JsonResult(null);
        }
        public IActionResult Mix()
        {
            string webRootPath = _hostingEnvironment.WebRootPath;

            var l = new Logic(webRootPath);
            l.mix();

            return new JsonResult(null);
        }

        public IActionResult Privacy()
        {
            return View();
        }

        [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
        public IActionResult Error()
        {
            return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
        }
    }
}
