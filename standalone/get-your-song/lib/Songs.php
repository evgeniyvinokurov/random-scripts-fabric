<?php
class Songs {    

    public static function getSongs() {
        $handle = fopen("./lib/songs.csv", "r");
        $songs = array();
        while (($data = fgetcsv($handle)) !== FALSE) {
            $songs[] = $data;
        }
        return $songs;
    }
}


?>