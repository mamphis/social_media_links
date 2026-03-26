<?php
namespace Mamphis\Module\SML\Site\Dispatcher;

\defined('_JEXEC') or die;

use Joomla\CMS\Factory;
use Joomla\CMS\Dispatcher\DispatcherInterface;
use Joomla\CMS\Application\CMSApplicationInterface;
use Joomla\Input\Input;
use Joomla\CMS\Language\Text;
use Joomla\Registry\Registry;
use Mamphis\Module\SML\Site\Helper\LogoHelper;

class Dispatcher implements DispatcherInterface
{
    protected $module;
    
    protected $app;

    public function __construct(\stdClass $module, CMSApplicationInterface $app, Input $input)
    {
        $this->module = $module;
        $this->app = $app;
    }

    public function dispatch()
    {
        $language = $this->app->getLanguage();
        $language->load('mod_social_media_links', JPATH_BASE . '/modules/mod_social_media_links');

        $document = $this->app->getDocument();        
        $wam = $document->getWebAssetManager();
        $wam->getRegistry()->addRegistryFile('media/mod_social_media_links/joomla.asset.json');
        $wam->useStyle('sml_main');

        $links = new Registry($this->module->params);
        
        echo '<div class="sml-links">';
        $linksArray = ['instagram', 'facebook', 'twitter', 'linkedin', 'youtube'];
        foreach ($linksArray as $link) {
            if ($links->get($link))
            {
                echo '<div class="sml-link"><a href="' . htmlspecialchars($links->get($link), ENT_QUOTES, 'UTF-8') . '" title="' . Text::_('MOD_SML_LINKS_LABEL_' . strtoupper($link)) . '" target="_blank">' . LogoHelper::getLogo($link) . '</a></div>';
            }
        }
        echo '</div>';
    }
}