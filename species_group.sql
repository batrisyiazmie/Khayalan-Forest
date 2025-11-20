-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: May 08, 2024 at 11:51 AM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `khayalan_forest`
--

-- --------------------------------------------------------

--
-- Table structure for table `species_group`
--

CREATE TABLE `species_group` (
  `COL 1` varchar(13) DEFAULT NULL,
  `COL 2` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_general_ci;

--
-- Dumping data for table `species_group`
--

INSERT INTO `species_group` (`COL 1`, `COL 2`) VALUES
('SPECIES GROUP', ''),
('', ''),
('SPGROUP', 'NAME'),
('1', 'Mersawa'),
('2', 'Keruing'),
('3', 'Dip Commercial'),
('4', 'Dip NonCommercial'),
('5', 'NonDip Commercial'),
('6', 'NonDip NonCommercial');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
