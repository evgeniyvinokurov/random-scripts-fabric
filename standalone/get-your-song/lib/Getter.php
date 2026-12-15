<?php
class Getter {	    
	public $salts = "";
	public $i = 0;

	public function __construct($salts) {
		$salts = explode(" ", trim($salts));
		$this->salts = $salts;
	}
	
	function getone($salt, $ar){	
		$lengthar = count($ar);
		$sums = 0;
		$saltsar = str_split($salt);

		foreach($saltsar as $char){
			$sums = $sums + ord($char);
		}
		
		$answer = ceil($sums % $lengthar);	
		
		$this->i = $this->i + 1;
		if ($this->i > count($this->salts)) {
			return false;
		}
		return $ar[$answer];
	}	
		
	function answer($salt){
		$answers = array(1 ,1 ,1 ,0 ,0);
		$ans = $this->getone($salt, $answers);

		if ($ans > 0.5 || false)
			return true;
		else
			return false;
	}
	
	public function getsong($ar){
		$length = count($ar);
		$item = false;
		$yes = false;		
		
		$j = 0;
		$stopcount = 100;
		
		while (!$yes) {
			$salt = $this->salts[$this->i];

			$item = $this->getone($salt, $ar);			
			$yes = $this->answer($salt);			

			if ($j > $stopcount || !$item){
				$yes = true;
			}
			$j = $j + 1;
		}

		return $item;
	}
}

?>
