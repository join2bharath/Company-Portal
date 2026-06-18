-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Apr 19, 2025 at 12:15 PM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `1resumeanadb`
--

-- --------------------------------------------------------

--
-- Table structure for table `applytb`
--

CREATE TABLE `applytb` (
  `id` bigint(10) NOT NULL auto_increment,
  `Uname` varchar(250) NOT NULL,
  `jobtitle` varchar(250) NOT NULL,
  `Resume` varchar(250) NOT NULL,
  `CompanyName` varchar(250) NOT NULL,
  `Status` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `applytb`
--


-- --------------------------------------------------------

--
-- Table structure for table `companytb`
--

CREATE TABLE `companytb` (
  `id` bigint(20) NOT NULL auto_increment,
  `Name` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `Email` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Password` varchar(250) NOT NULL,
  `status` varchar(250) NOT NULL,
  `RegNo` varchar(50) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `companytb`
--


-- --------------------------------------------------------

--
-- Table structure for table `jobtb`
--

CREATE TABLE `jobtb` (
  `Id` bigint(10) NOT NULL auto_increment,
  `Companyname` varchar(250) NOT NULL,
  `JobTitle` varchar(250) NOT NULL,
  `Location` varchar(250) NOT NULL,
  `TotalVacancy` varchar(250) NOT NULL,
  `Website` varchar(250) NOT NULL,
  `Description` varchar(1000) NOT NULL,
  PRIMARY KEY  (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `jobtb`
--


-- --------------------------------------------------------

--
-- Table structure for table `regtb`
--

CREATE TABLE `regtb` (
  `id` bigint(10) NOT NULL auto_increment,
  `Name` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `Email` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Password` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `regtb`
--


-- --------------------------------------------------------

--
-- Table structure for table `temptb`
--

CREATE TABLE `temptb` (
  `Id` bigint(10) NOT NULL auto_increment,
  `jid` varchar(250) NOT NULL,
  `Companyname` varchar(250) NOT NULL,
  `JobTitle` varchar(250) NOT NULL,
  `Location` varchar(250) NOT NULL,
  `TotalVacancy` varchar(250) NOT NULL,
  `Website` varchar(250) NOT NULL,
  `Description` varchar(1000) NOT NULL,
  PRIMARY KEY  (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `temptb`
--

