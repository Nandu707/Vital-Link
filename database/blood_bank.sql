-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Apr 02, 2026 at 09:21 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `blood_bank`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `key` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`username`, `password`, `key`) VALUES
('admin', 'admin', 'xyz123');

-- --------------------------------------------------------

--
-- Table structure for table `bb_donor`
--

CREATE TABLE `bb_donor` (
  `id` int(11) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `name` varchar(20) NOT NULL,
  `gender` varchar(10) NOT NULL,
  `dob` varchar(15) NOT NULL,
  `address` varchar(50) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `city` varchar(20) NOT NULL,
  `blood_grp` varchar(20) NOT NULL,
  `donor` varchar(20) NOT NULL,
  `pass` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bb_donor`
--

INSERT INTO `bb_donor` (`id`, `uname`, `name`, `gender`, `dob`, `address`, `mobile`, `email`, `city`, `blood_grp`, `donor`, `pass`) VALUES
(1, 'BBH1', 'Siva', 'Male', '1999-12-12', 'DD Nagar', 8977495254, 'siva11@gmail.com', 'Trichy', 'A+ve', 'BD1', '1234'),
(2, 'BBH1', 'Rahul', 'Male', '1995-03-02', '44, KJ Nagar', 8879956143, 'rahul@gmail.com', 'Thanjavur', 'O+ve', 'BD2', '1234'),
(3, 'BBH2', 'Rekha', 'Female', '1991-04-04', 'RR Nagar', 8875644985, 'rekha@gmail.com', 'Madurai', 'B+ve', 'BD3', '1234'),
(4, 'BBH2', 'Sankar', 'Male', '1993-06-05', 'FF Nagar', 8895477147, 'sankar@gmail.com', 'Madurai', 'A-ve', 'BD4', '1234');

-- --------------------------------------------------------

--
-- Table structure for table `bb_donor_data`
--

CREATE TABLE `bb_donor_data` (
  `id` int(11) NOT NULL,
  `donor_id` varchar(20) NOT NULL,
  `name` varchar(20) NOT NULL,
  `gender` varchar(10) NOT NULL,
  `dob` varchar(20) NOT NULL,
  `age` int(11) NOT NULL,
  `blood_grp` varchar(10) NOT NULL,
  `contact` varchar(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `address` varchar(50) NOT NULL,
  `district` varchar(20) NOT NULL,
  `pincode` varchar(20) NOT NULL,
  `latitude` varchar(20) NOT NULL,
  `longitude` varchar(20) NOT NULL,
  `screening_date` varchar(20) NOT NULL,
  `last_donation` varchar(20) NOT NULL,
  `donate_count` int(11) NOT NULL,
  `availability` varchar(20) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `pass` varchar(20) NOT NULL,
  `hospital` varchar(100) NOT NULL,
  `cert_issued` varchar(10) NOT NULL,
  `hname` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bb_donor_data`
--

INSERT INTO `bb_donor_data` (`id`, `donor_id`, `name`, `gender`, `dob`, `age`, `blood_grp`, `contact`, `email`, `address`, `district`, `pincode`, `latitude`, `longitude`, `screening_date`, `last_donation`, `donate_count`, `availability`, `uname`, `pass`, `hospital`, `cert_issued`, `hname`) VALUES
(1, 'DNR1406', 'Murali', 'Male', '2003-06-02', 23, 'A+', '8248052603', 'muthu@themind.co.in', 'Trichy', 'Trichy', '345679', '10.835437', '78.690248', '02-04-2026', '02-04-2026', 0, '', '-', '1234', 'Neuro One Hospital', 'Yes', 'BBH4'),
(2, 'DNR1407', 'Kamal', 'Male', '1999-02-17', 27, 'A+', '8248052603', 'muthu@oculusit.in', 'TN45, Karur Bypass, Chatram', 'Trichy', '606789', '10.836277', '78.689169', '02-04-2026', '', 0, '', '-', '1234', 'Neuro One Hospital', 'No', 'BBH4');

-- --------------------------------------------------------

--
-- Table structure for table `bb_register`
--

CREATE TABLE `bb_register` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `location` varchar(30) NOT NULL,
  `city` varchar(30) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `pass` varchar(20) NOT NULL,
  `utype` varchar(20) NOT NULL,
  `status` int(11) NOT NULL,
  `latitude` varchar(20) NOT NULL,
  `longitude` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bb_register`
--

INSERT INTO `bb_register` (`id`, `name`, `mobile`, `email`, `location`, `city`, `uname`, `pass`, `utype`, `status`, `latitude`, `longitude`) VALUES
(1, 'Kauvery Hospital, Trichy', 9985424163, 'apollo@gmail.com', '55, TN Nagar', 'Trichy', 'BBH1', '123456', 'Blood Bank', 1, '10.816914', '78.681080'),
(2, 'Apollo Speciality Hospital, Madurai', 7758944158, 'krishna@gmail.com', '44, MK Road,', 'Madurai', 'BBH2', '123456', 'Blood Bank', 1, '9.928182', '78.149128'),
(3, 'Indira Gandhi Government Hospital', 9895231418, 'iggovhs@gmail.com', 'Kathirkamam', 'Pondicherry', 'BBH3', '1234', 'Blood Bank', 2, '11.931621', '79.83233'),
(4, 'Neuro One Hospital', 8248052603, 'muthu@themind.co.in', 'TN56, Karrur Bypass, chatram', 'Trichy', 'BBH4', '1234', 'Hospital', 1, '10.834781', '78.691192');

-- --------------------------------------------------------

--
-- Table structure for table `bb_send`
--

CREATE TABLE `bb_send` (
  `id` int(11) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `message` varchar(100) NOT NULL,
  `etime` varchar(20) NOT NULL,
  `blood_grp` varchar(10) NOT NULL,
  `rdate` varchar(15) NOT NULL,
  `status` int(11) NOT NULL,
  `units` int(11) default NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bb_send`
--

INSERT INTO `bb_send` (`id`, `uname`, `message`, `etime`, `blood_grp`, `rdate`, `status`, `units`) VALUES
(1, 'BBH1', 'blood needed', 'tomorrow 3pm', 'B+', '03-06-2025', 0, NULL),
(2, 'BBH3', 'Blood needed', 'tomorrow 3pm', 'A+', '05-06-2025', 0, NULL),
(3, 'BBH4', 'Urgent A+ blood needed.\r\nEmergency surgery case', 'Toady 6pm', 'A+', '02-04-2026', 0, 2);

-- --------------------------------------------------------

--
-- Table structure for table `bb_send_donor`
--

CREATE TABLE `bb_send_donor` (
  `id` int(11) NOT NULL,
  `sid` int(11) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `donor` varchar(20) NOT NULL,
  `blood_grp` varchar(10) NOT NULL,
  `status` int(11) NOT NULL,
  `rdate` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bb_send_donor`
--

INSERT INTO `bb_send_donor` (`id`, `sid`, `uname`, `donor`, `blood_grp`, `status`, `rdate`) VALUES
(1, 1, 'BBH1', 'DNR1401', 'B+', 1, '03-06-2025'),
(2, 2, 'BBH3', 'DNR1402', 'A+', 1, '05-06-2025'),
(3, 2, 'BBH3', 'DNR1403', 'A+', 0, ''),
(4, 2, 'BBH3', 'DNR1404', 'A+', 1, '05-06-2025'),
(5, 3, 'BBH4', 'DNR1406', 'A+', 3, '02-04-2026');
