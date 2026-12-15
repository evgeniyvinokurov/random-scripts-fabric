<?php	
	include "./lib/Songs.php";
	include "./lib/Getter.php";
	
	$salts = $_GET["text"];
	$g = new Getter($salts);

	$songs = Songs::getSongs();	
	
	$song = true;
	$ids = []; 
	while(!empty($song)){	
		$song = $g->getsong($songs);
		if (!in_array($song[0], $ids)){
			$ids[] = $song[0];
			echo $song[1]." ".$song[2]."<br/>";
		}
	}
?>
